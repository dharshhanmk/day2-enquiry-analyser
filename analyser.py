import readline
import os
from typing import Literal
from dotenv import load_dotenv
from google import genai
from google.genai import types 
from pydantic import BaseModel,Field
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
        print("\n Front Desk:call",result.phone or"(No number given)")