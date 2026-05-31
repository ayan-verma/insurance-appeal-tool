import fitz 
doc = fitz.open("carc_codes.pdf")
print("pages:", doc.page_count)
text = doc[0].get_text()
print(text[:200])
doc.close()