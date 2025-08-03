from fpdf import FPDF

class PDF(FPDF):
    def header(self):
        self.set_font("Courier", "B", 24)
        self.cell(0, 10, "CS50 Shirtificate", align="C", ln=True)
        self.ln(20)

def main():
    name = input("Name: ")

    pdf = PDF()
    pdf.add_page()
    pdf.set_auto_page_break(auto=False)

    image_x = 25
    image_y = 60
    image_w = 160
    image_h = 160

    pdf.image("shirtificate.png", x=image_x, y=image_y, w=image_w)

    pdf.set_font("Courier", "B", 20)
    pdf.set_text_color(254, 254, 254)

    text = f"{name} took CS50"
    text_width = pdf.get_string_width(text)
    page_width = pdf.w
    text_x = (page_width - text_width) / 2
    text_y = 145

    pdf.text(x=text_x, y=text_y, txt=text)

    pdf.output("shirtificate.pdf")

if __name__ == "__main__":
    main()
