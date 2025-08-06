import toga
from toga.style import Pack
from toga.style.pack import COLUMN


class KalakaarApp(toga.App):
    def startup(self):
        # Create a box to hold the WebView
        main_box = toga.Box(style=Pack(direction=COLUMN))

        # Create the WebView with your website URL
        self.webview = toga.WebView(
            url="https://kalakaar-productions.vercel.app/",
            style=Pack(flex=1)
        )

        # Add the WebView to the layout
        main_box.add(self.webview)

        # Create the main window and set its content
        self.main_window = toga.MainWindow(title=self.formal_name)
        self.main_window.content = main_box
        self.main_window.show()


def main():
    return KalakaarApp()
