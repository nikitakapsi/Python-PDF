from fpdf import FPDF
import pandas as pd
pdf=FPDF(orientation='P',unit='mm',format='letter')
pdf.set_font('Times','B',size=12)

df=pd.read_csv("topics.csv")
for index,row in df.iterrows():
    pdf.add_page()
    pdf.set_text_color(100,100,100)
    pdf.set_font('Times','B',size=12)
    pdf.cell(w=0, h=12, txt=row['Topic'],ln=1)
    pdf.line(10,20,210,20)








pdf.output('test.pdf')
