import fitz
from .util import clean_text


def extract_text_from_pdf(pdf_path: str)->str:
  
   doc = fitz.open(pdf_path)
   all_text = []
   for page in doc:
       text = page.get_text("text")
       cleaned_text = clean_text(text)
       all_text.append(cleaned_text)


   all_cleaned_text =  "\n".join(all_text)
   return all_cleaned_text