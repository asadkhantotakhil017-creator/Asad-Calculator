from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.gridlayout import GridLayout
from kivy.uix.button import Button
from kivy.uix.label import Label
from kivy.core.window import Window
from kivy.utils import get_color_from_hex

Window.clearcolor = get_color_from_hex("#101827")

class AsadCalculator(App):
    def build(self):
        self.expr = ""
        root = BoxLayout(orientation="vertical", padding=14, spacing=10)
        root.add_widget(Label(text="ASAD CALCULATOR", size_hint_y=.13, font_size="22sp", bold=True))
        self.display = Label(text="0", size_hint_y=.22, font_size="42sp", halign="right", valign="middle")
        self.display.bind(size=lambda obj, size: setattr(obj, "text_size", size))
        root.add_widget(self.display)
        grid = GridLayout(cols=4, spacing=8, size_hint_y=.65)
        rows = [["AC","DEL","%","÷"],["7","8","9","×"],["4","5","6","−"],["1","2","3","+"],["0",".","="," "]]
        for row in rows:
            for key in row:
                if key == " ":
                    grid.add_widget(Label()); continue
                color = "#26354D"
                if key in ["÷","×","−","+"]: color = "#1769AA"
                if key == "=": color = "#13A477"
                if key in ["AC","DEL","%"]: color = "#43536D"
                b = Button(text=key, font_size="23sp", bold=True, background_normal="", background_color=get_color_from_hex(color))
                b.bind(on_press=self.press); grid.add_widget(b)
        root.add_widget(grid)
        return root

    def press(self, btn):
        k = btn.text
        if k == "AC":
            self.expr = ""; self.display.text = "0"
        elif k == "DEL":
            self.expr = self.expr[:-1]; self.display.text = self.expr or "0"
        elif k == "=":
            try:
                s = self.expr.replace("×","*").replace("÷","/").replace("−","-")
                if not s or any(c not in "0123456789.+-*/()% " for c in s): raise ValueError
                self.expr = str(eval(s, {"__builtins__": {}}, {})); self.display.text = self.expr
            except ZeroDivisionError:
                self.expr = ""; self.display.text = "Cannot divide by zero"
            except Exception:
                self.expr = ""; self.display.text = "Invalid input"
        elif k == "%":
            try:
                self.expr = str(float(self.expr)/100); self.display.text = self.expr
            except Exception:
                self.expr = ""; self.display.text = "Invalid input"
        else:
            self.expr += k; self.display.text = self.expr

if __name__ == "__main__":
    AsadCalculator().run()
