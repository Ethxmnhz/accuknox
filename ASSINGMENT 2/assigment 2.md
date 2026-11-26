# Assignment 2
 
## Rating
 
**B** – can code under supervision for all 3
 
---
 
## Key components of LLM chatbot
 
i will explain with what i have built in my app [hackosquad.com](https://hackosquad.com)
 
### 1. Model
 
first key component is the model itself. i used cloudflare workers ai and the model i used is deepseek
 
### 2. System prompt
 
another key component is system prompt. i have given a context file which goes every time with the message. you can also say it as a system prompt that has some level 1 instructions like what to do and what not to do
 
### 3. Backend layer
 
now the backend layer is another key component. there i have put user data, like i have given my chatbot agent access of tools so he can safely query some allowed (safe) data about the user and answer him
 
another thing is user screen context, i am trying to implement this. like i want to make ai see what user is seeing in real time, so in context i want to give user screen data of the platform itself to ai
 
### 4. Guardrails and monitoring
 
another key component is guardrails and monitoring, it is there but i have not implemented it yet as its costly

### Frontend and UI is obvious
 