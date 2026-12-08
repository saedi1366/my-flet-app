from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.button import Button
from kivy.utils import platform

# بررسی اینکه آیا در اندروید اجرا می‌شویم یا خیر
if platform == 'android':
    from jnius import autoclass, PythonJavaClass, java_method
    from android import activity
    
    Context = autoclass('android.content.Context')
    Intent = autoclass('android.content.Intent')
    Telephony = autoclass('android.provider.Telephony')
    SmsMessage = autoclass('android.telephony.SmsMessage')
    IntentFilter = autoclass('android.content.IntentFilter')
    ContentValues = autoclass('android.content.ContentValues')
    PythonActivity = autoclass('org.kivy.android.PythonActivity')

    SPAM_KEYWORDS = ['تبلیغ', 'تخفیف', 'فروش', 'حراج', 'کد تخفیف', 'لغو ۱۱', 'لغو11']

    class SmsReceiver(PythonJavaClass):
        __javainterfaces__ = ['android/content/BroadcastReceiver']
        __javacontext__ = 'app'

        @java_method('(Landroid/content/Context;Landroid/content/Intent;)V')
        def onReceive(self, context, intent):
            try:
                pdus = intent.getExtras().get("pdus")
                if not pdus:
                    return

                for pdu in pdus:
                    sms = SmsMessage.createFromPdu(pdu)
                    body = sms.getMessageBody()
                    sender = sms.getOriginatingAddress()
                    timestamp = sms.getTimestampMillis()

                    print(f"دریافت پیامک از {sender}: {body}")

                    is_spam = any(keyword in body for keyword in SPAM_KEYWORDS)

                    if is_spam:
                        print(">>> پیامک تبلیغاتی شناسایی شد. مسدود شد.")
                        # در اندروید ۱۱، برای جلوگیری از ذخیره، کافی است آن را در صندوق ورودی ذخیره نکنیم
                        continue

                    self._save_to_inbox(sender, body, timestamp)
            except Exception as e:
                print(f"خطا در دریافت پیامک: {e}")

        def _save_to_inbox(self, address, body, timestamp):
            try:
                resolver = PythonActivity.mActivity.getContentResolver()
                values = ContentValues()
                values.put("address", address)
                values.put("body", body)
                values.put("date", timestamp)
                values.put("read", 0)
                values.put("seen", 0)
                values.put("type", 1)

                uri = resolver.insert(Telephony.Sms.Inbox.CONTENT_URI, values)
                print(f">>> پیامک عادی ذخیره شد: {uri}")
            except Exception as e:
                print(f"!!! نوشتن پیامک ناموفق: {e}")
else:
    # در صورتی که روی کامپیوتر اجرا شود، فقط یک پیام نمایش می‌دهد
    class SmsReceiver:
        def onReceive(self, context, intent):
            pass

class SmsBlockerApp(App):
    def build(self):
        layout = BoxLayout(orientation='vertical', padding=20, spacing=20)
        
        # بررسی مجوز اپلیکیشن پیش‌فرض پیامک
        status_text = "فیلتر پیامک تبلیغاتی فعال است\n"
        
        if platform == 'android':
            try:
                # بررسی اینکه آیا اپلیکیشن پیش‌فرض پیامک است یا خیر
                default_sms_app = Telephony.Sms.getDefaultSmsPackage(PythonActivity.mActivity)
                package_name = PythonActivity.mActivity.getPackageName()
                
                if default_sms_app != package_name:
                    status_text += "\n⚠️ لطفاً این برنامه را به عنوان «اپلیکیشن پیامک پیش‌فرض» تنظیم کنید."
            except Exception as e:
                print(f"خطا در بررسی وضعیت: {e}")

            self.receiver = SmsReceiver()
            intent_filter = IntentFilter()
            intent_filter.addAction(Telephony.Sms.Intents.SMS_DELIVER_ACTION)

            try:
                PythonActivity.mActivity.registerReceiver(
                    self.receiver,
                    intent_filter,
                    "android.permission.BROADCAST_SMS",
                    None
                )
                status_text += "\n✅ گیرنده پیامک با موفقیت ثبت شد."
            except Exception as e:
                status_text += f"\n❌ خطا در ثبت گیرنده: {e}"
        
        layout.add_widget(Label(text=status_text, font_name='Vazirmatn-Regular.ttf' if platform == 'android' else None))
        
        return layout

    def on_stop(self):
        if platform == 'android':
            try:
                PythonActivity.mActivity.unregisterReceiver(self.receiver)
            except Exception:
                pass

if __name__ == '__main__':
    SmsBlockerApp().run()
