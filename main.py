
import qrcode
from PIL import Image, ImageDraw
import numpy as np
from kivy.app import App
from kivy.uix.button import Button
from kivy.uix.textinput import TextInput
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.colorpicker import ColorPicker
from kivy.uix.popup import Popup
from kivy.uix.filechooser import FileChooserListView


class QRApp(App):
    def build(self):
        self.layout = BoxLayout(orientation='vertical', padding=10, spacing=10)
        self.block_color = (0, 0, 0)  # Default block color (black)
        self.gradient_start_color = (0, 0, 255)  # Default gradient start color (blue)
        self.gradient_end_color = (255, 0, 0)  # Default gradient end color (red)
        self.logo_path = None  # Default logo path (None)
        self.is_round_shape = True  # Default to round shape

        # QR code text input
        self.text_input = TextInput(hint_text='Enter text for QR Code', size_hint=(1, 0.1), multiline=False)
        self.layout.add_widget(self.text_input)

        # Button to generate QR code
        self.generate_button = Button(text='Generate QR Code', size_hint=(1, 0.1))
        self.generate_button.bind(on_press=self.generate_qr)
        self.layout.add_widget(self.generate_button)

        # Button to choose block color
        self.block_color_button = Button(text='Choose Block Color', size_hint=(1, 0.1))
        self.block_color_button.bind(on_press=self.choose_block_color)
        self.layout.add_widget(self.block_color_button)

        # Button to choose gradient colors
        self.gradient_color_button = Button(text='Choose Gradient Colors', size_hint=(1, 0.1))
        self.gradient_color_button.bind(on_press=self.choose_gradient_colors)
        self.layout.add_widget(self.gradient_color_button)

        # Button to choose logo
        self.logo_button = Button(text='Choose Logo', size_hint=(1, 0.1))
        self.logo_button.bind(on_press=self.choose_logo)
        self.layout.add_widget(self.logo_button)

        # Button to toggle between round or square blocks
        self.toggle_shape_button = Button(text='Switch Block Shape', size_hint=(1, 0.1))
        self.toggle_shape_button.bind(on_press=self.toggle_block_shape)
        self.layout.add_widget(self.toggle_shape_button)

        # Result label
        self.result_label = Label(text='QR code will appear here', size_hint=(1, 0.1))
        self.layout.add_widget(self.result_label)

        return self.layout

    def generate_qr(self, instance):
        data = self.text_input.text.strip()
        if not data:
            self.result_label.text = 'Please enter text for the QR code!'
            return

        # Generate QR code
        qr = qrcode.QRCode(
            version=1,
            error_correction=qrcode.constants.ERROR_CORRECT_H,
            box_size=10,
            border=4
        )
        qr.add_data(data)
        qr.make(fit=True)

        qr_matrix = qr.get_matrix()
        matrix_size = len(qr_matrix)
        box_size = 20
        qr_width = matrix_size * box_size
        qr_height = matrix_size * box_size

        # Create gradient background
        gradient = Image.new("RGBA", (qr_width, qr_height), (255, 255, 255, 0))
        gradient_draw = ImageDraw.Draw(gradient)
        for x, color in enumerate(np.linspace(0, 255, qr_width)):
            r = int(self.gradient_start_color[0] + (self.gradient_end_color[0] - self.gradient_start_color[0]) * (color / 255))
            g = int(self.gradient_start_color[1] + (self.gradient_end_color[1] - self.gradient_start_color[1]) * (color / 255))
            b = int(self.gradient_start_color[2] + (self.gradient_end_color[2] - self.gradient_start_color[2]) * (color / 255))
            gradient_draw.line([(x, 0), (x, qr_height)], fill=(r, g, b, 255))

        # Create QR code with selected block shape
        qr_image = Image.new("RGBA", (qr_width, qr_height), (255, 255, 255, 0))
        draw = ImageDraw.Draw(qr_image)
        for row in range(matrix_size):
            for col in range(matrix_size):
                if qr_matrix[row][col]:
                    x_center = col * box_size + box_size // 2
                    y_center = row * box_size + box_size // 2
                    if self.is_round_shape:
                        # Draw circle
                        radius = box_size // 2
                        draw.ellipse(
                            [
                                (x_center - radius, y_center - radius),
                                (x_center + radius, y_center + radius)
                            ],
                            fill=self.block_color
                        )
                    else:
                        # Draw square (default)
                        x0 = col * box_size
                        y0 = row * box_size
                        x1 = x0 + box_size
                        y1 = y0 + box_size
                        draw.rectangle(
                            [(x0, y0), (x1, y1)],
                            fill=self.block_color
                        )

        # Composite gradient and QR code
        qr_with_gradient = Image.alpha_composite(gradient, qr_image)

        # Add logo if available
        if self.logo_path:
            try:
                logo = Image.open(self.logo_path).convert("RGBA")
                logo_size = qr_width // 6
                logo = logo.resize((logo_size, logo_size), Image.LANCZOS)
                logo_position = ((qr_width - logo_size) // 2, (qr_height - logo_size) // 2)
                qr_with_gradient.paste(logo, logo_position, mask=logo)
            except Exception as e:
                print(f"Error loading logo: {e}")

        # Save and show the result
        qr_with_gradient.save("custom_qr_code.png")
        self.result_label.text = 'QR code saved as "custom_qr_code.png"'

    def choose_block_color(self, instance):
        color_picker = ColorPicker()
        confirm_button = Button(text='Confirm', size_hint=(1, 0.1))
        confirm_button.bind(on_press=lambda x: self.confirm_color(color_picker))

        layout = BoxLayout(orientation='vertical')
        layout.add_widget(color_picker)
        layout.add_widget(confirm_button)

        popup = Popup(title="Select Block Color", content=layout, size_hint=(0.9, 0.9))
        popup.open()
        self.color_picker_popup = popup

    def confirm_color(self, color_picker):
        rgba_color = color_picker.color
        self.block_color = (int(rgba_color[0] * 255), int(rgba_color[1] * 255), int(rgba_color[2] * 255))
        self.color_picker_popup.dismiss()

    def choose_gradient_colors(self, instance):
        color_picker_start = ColorPicker()
        color_picker_end = ColorPicker()
        confirm_button = Button(text='Confirm', size_hint=(1, 0.1))
        confirm_button.bind(on_press=lambda x: self.confirm_gradient_colors(color_picker_start, color_picker_end))

        layout = BoxLayout(orientation='vertical')
        layout.add_widget(Label(text="Select Gradient Start Color"))
        layout.add_widget(color_picker_start)
        layout.add_widget(Label(text="Select Gradient End Color"))
        layout.add_widget(color_picker_end)
        layout.add_widget(confirm_button)

        popup = Popup(title="Select Gradient Colors", content=layout, size_hint=(0.9, 0.9))
        popup.open()
        self.gradient_popup = popup

    def confirm_gradient_colors(self, color_picker_start, color_picker_end):
        start_rgba = color_picker_start.color
        end_rgba = color_picker_end.color
        self.gradient_start_color = (int(start_rgba[0] * 255), int(start_rgba[1] * 255), int(start_rgba[2] * 255))
        self.gradient_end_color = (int(end_rgba[0] * 255), int(end_rgba[1] * 255), int(end_rgba[2] * 255))
        self.gradient_popup.dismiss()

    def choose_logo(self, instance):
        layout = BoxLayout(orientation='vertical', spacing=10)
        self.file_chooser = FileChooserListView(size_hint=(1, 0.8), path=".")
        confirm_button = Button(text="Confirm", size_hint=(1, 0.1))
        confirm_button.bind(on_press=self.confirm_logo)

        layout.add_widget(self.file_chooser)
        layout.add_widget(confirm_button)

        popup = Popup(title="Select Logo", content=layout, size_hint=(0.9, 0.9))
        popup.open()
        self.logo_popup = popup

    def confirm_logo(self, instance):
        self.logo_path = self.file_chooser.selection[0] if self.file_chooser.selection else None
        self.logo_popup.dismiss()

    def toggle_block_shape(self, instance):
        # Toggle between round and square
        self.is_round_shape = not self.is_round_shape
        shape = "Round" if self.is_round_shape else "Square"
        instance.text = f"Switch to {shape} Shape"


if __name__ == '__main__':
    QRApp().run()
