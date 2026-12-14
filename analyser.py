import readline
import re
import os
from typing import Literal
from dotenv import load_dotenv
from google import genai
from google.genai import types 
from pydantic import BaseModel,Field,field_validator,model_validator
load_dotenv()
client=genai.Client()
MODEL=os.getenv("GEMINI_MODEL","gemini-3.5-flash-lite")
class Enquiry(BaseModel):
    name:str|None=Field(description="Person'name or null if not given")
    phone:str|None=Field(description="Indian Mobile number or null if not given")
    course:str|None=Field(description="Course they are interested in or null if not given")
    batch_preference:Literal["morning","afternoon","evening","weekend","unknown"]
    urgency:Literal["high","medium","low"]
    language:str=Field(description="Language of the message,e.g. English,Tamil,Tanglish")
    summary:str=Field(description="One short sentence for the front desk ")
    phone_issue: str | None = Field(default=None, description="Always leave null. Filled by the application, not the AI.")
    @model_validator(mode="after")
    def check_phone(self):
        self.phone_issue = None                     # OUR code owns this field, never trust the AI's value
        if self.phone is None:
            return self                             # no number given, nothing to check
        digits = re.sub(r"\D", "", self.phone)
        if len(digits) == 12 and digits.startswith("91"):
            digits = digits[2:]
        if re.fullmatch(r"[6-9]\d{9}", digits):
            self.phone = digits                     # valid: keep the cleaned number
        else:
            self.phone_issue = f"invalid number given: {self.phone}"
            self.phone = None                       # invalid: don't let anyone call it
        return self
SYSTEM_PROMPT=(
    "You extract details from students enquiries sent to Sri Kalki Computers,"
    "a computer training instiute in pondicherry,"
    "Use ONLY information present in the message.Never invent a name or phone number "

)
def analyse(message:str)->Enquiry|None:
    response=client.models.generate_content(
        model=MODEL,
        contents=message,
        config=types.GenerateContentConfig(
            system_instruction=SYSTEM_PROMPT,
            temperature=0.1,
            response_mime_type="application/json",
            response_schema=Enquiry,
        ),
    )
    return response.parsed
if __name__ == "__main__":
    msg=input("Paste an Enquiry:").strip()
    result=analyse(msg)
    if result is None:
        print("Could not read the AI's reply.")
    else:
        print(result.model_dump_json(indent=2))
        print("\nFront desk: call", result.phone or "(no valid number)")
        if result.phone_issue:
            print("⚠️", result.phone_issue, "- please ask them for the correct number")