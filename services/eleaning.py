
from jnius import autoclass
from android.runnable import run_on_ui_thread
from kivy.core.window import Window

class ELearningService:
    def __init__(self):
        self.webview = None
        self.activity = None

    @run_on_ui_thread
    def open(self):

        try:
            PythonActivity = autoclass('org.kivy.android.PythonActivity')
            WebView = autoclass('android.webkit.WebView')
            WebViewClient = autoclass('android.webkit.WebViewClient')
            LayoutParams = autoclass('android.widget.FrameLayout$LayoutParams')
            self.activity = PythonActivity.mActivity

            # Prevent multiple WebViews
            if self.webview is not None:
                self.webview.bringToFront()
                return

            # Create WebView
            self.webview = WebView(self.activity)

            # Configure WebView
            settings = self.webview.getSettings()

            settings.setJavaScriptEnabled(True)
            settings.setDomStorageEnabled(True)
            settings.setDatabaseEnabled(True)

            settings.setSupportZoom(True)
            settings.setBuiltInZoomControls(True)
            settings.setDisplayZoomControls(False)

            # Handle navigation
            self.webview.setWebViewClient(WebViewClient())

            # Load IAA E-Learning
            self.webview.loadUrl("https://elearning.iaa.ac.tz")

            # Add WebView above Kivy
            params = LayoutParams(LayoutParams.MATCH_PARENT, LayoutParams.MATCH_PARENT)
            self.activity.addContentView(self.webview,params)
            Window.bind(on_keyboard=self.on_back)

        except Exception as e:
            print(f"E-Learning Error: {e}")

    def on_back(self, window, key, *args):
        if key == 27 and self.webview is not None:
            self.go_back()
            return True
        return False

    @run_on_ui_thread
    def go_back(self):
        if self.webview is None:
            return
        if self.webview.canGoBack():
            self.webview.goBack()
        else:
            self.close()

    @run_on_ui_thread
    def close(self):
        if self.webview is not None:
            self.webview.stopLoading()
            parent = self.webview.getParent()
            if parent is not None:
                parent.removeView(self.webview)

            self.webview.destroy()
            self.webview = None

        Window.unbind(on_keyboard=self.on_back)
