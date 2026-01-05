from langchain_huggingface import HuggingFaceEndpoint, ChatHuggingFace
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.messages import AIMessage, HumanMessage, SystemMessage
import dotenv
from langchain_core.prompts import PromptTemplate
from text_to_speech import text_to_speech
from langchain_core.runnables import RunnableLambda
dotenv.load_dotenv()
import base64

#llm= HuggingFaceEndpoint(
#    repo_id="deepseek-ai/DeepSeek-V3.2",
#    task="text-generation",
#)

#gfile="newoutput.mp3"
#rerecod=record_audio(gfile)
#promptmodel =stt_model(gfile)
#modelmm=ChatHuggingFace(llm=llm)
def encode_image_to_base64(image_path):
    with open(image_path, "rb") as image_file:
        return base64.b64encode(image_file.read()).decode('utf-8')


def brain_llm(query, image_path):
        newmodel=ChatGoogleGenerativeAI( model="gemini-2.5-flash",
                 temperature=0.7)

        message=[
              SystemMessage(content="You are a helpful AI assistant that helps people find information.And Act like professional Doctor dont mention I am AI i cannot provide medical advice . Note : Give response only with in 50 words "),
    
              HumanMessage( content=[
            {
                "type":"text",
                "text":query
            },
            {
                "type":"image_url",
                "image_url":{
                    "url":f"data:image/png;base64,{encode_image_to_base64(image_path)}"
                }
            }
        ] )
    ]
        return newmodel.invoke(message)