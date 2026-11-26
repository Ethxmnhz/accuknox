# Assignment 2
 
 
**B** – can code under supervision for all 3
 
---
 
## Key components of LLM chatbot
 
i will explain with what i have built in my app [hackosquad.com](https://hackosquad.com)
 
### 1. Model
 
first key component is the model itself. i used cloudflare workers ai and the model i used is deepseek
 
### 2. System prompt
 
another key component is system prompt. i have given a context file which goes every time with the message. you can also say it as a system prompt that has some level 1 instructions like what to do and what not to do
 
### 3. Backend layer
 
now the backend layer is another key component. there i have put user data like i have given my chatbot agent accesss of tools so he can safely query some allowed (safe) data about the user and answer him
 
another thing is user screen context, i am trying to implement this. like i want to make ai see what user is seeing in real time, so in context i want to give user screen data of the platform itself to ai
 
### 4. Guardrails and monitoring
 
another key component is guardrails and monitoring it is there but i have not implemented it yet as its costly

### Frontend and UI is obvious
 
 
## 3. Vector database
 
vector database searches data by meaning. every piece of text is converted into an embedding its just a long list of numbers that represents its meaning. if meaning is similar numbers are close to each othr
 
like in normal database if we query "reset password' it gives us exact that. but in vector database "how do i reset password" and "forgot password" both come up as they have somewhat similar meaning
 
i have not worked with vector database yet but with what have research
 
### My problem and choice
 
if i take my own platform hackosquad, i want my chatbot to give hints to users when they are stuck in a lab, from lab writeups and docs, but only for the lab they are in so it does not leak answers of other labs
 
i would choose **cloudflare vectorize** because my chatbot is already on cloudflare workers ai, so everything stays in one place, and it has metadata filtering so i can filter by lab id still blur idea.