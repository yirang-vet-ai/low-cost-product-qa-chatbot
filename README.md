<img src="cover.png" width="70%">

# Low-Cost Product Q&A Chatbot

A lightweight, low-cost product question-answering chatbot built with Python, Streamlit, and the OpenAI API.

![Python](https://img.shields.io/badge/Python-3.10+-3776AB?logo=python&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-App-FF4B4B?logo=streamlit&logoColor=white)
![OpenAI API](https://img.shields.io/badge/OpenAI-API-412991?logo=openai&logoColor=white)
![GPT-4o-mini](https://img.shields.io/badge/Model-GPT--4o--mini-0F172A)
![Prompt Engineering](https://img.shields.io/badge/Prompt-Engineering-2563EB)
![Session State](https://img.shields.io/badge/State-Session-14B8A6)
![Custom CSS](https://img.shields.io/badge/UI-Custom_CSS-8B5CF6)
![Base64 Background](https://img.shields.io/badge/Background-Base64_Image-22C55E)
![License](https://img.shields.io/badge/License-All_Rights_Reserved-red)

## Tech Stack
Python | Streamlit | OpenAI API | GPT-4o-mini | Prompt Engineering | Session State | Custom CSS | Base64 Background Rendering

Author: YIRANG JUNG  

All Rights Reserved © Yirang Jung (2026)


## Project Overview
This project was designed around a simple goal: build a chatbot that is inexpensive to run and easy to apply in a real prototype setting.

Instead of focusing only on model quality, the project prioritizes:
- low API cost
- easy local execution
- simple single-page interaction flow
- beginner-friendly UI
- practical product Q&A output

## Key Features
- Single-page Streamlit dashboard
- Example-question buttons for faster testing
- OpenAI-powered product Q&A generation
- Low-cost model strategy with GPT-4o-mini
- Bright-theme UI with glass-style cards
- Cover image and local background image support
- Session-based recent question history
- Clear usage guide and cost-awareness messaging

## Folder Structure
```text
low_cost_product_qa_chatbot/
├─ app.py
├─ requirements.txt
├─ .gitignore
├─ LICENSE.txt
├─ NOTICE.txt
├─ README.md
└─ assets/
   ├─ chatbot_cover.png
   └─ project_cover_16x9.png
```

## Run Locally
```bash
conda activate gru_nlp_env
cd /d C:\workspace_gru_nlp_env\chatbot_project
python -m pip install -r requirements.txt
python -m streamlit run app.py
```

## Environment Variable
Set your OpenAI API key before running the app.

Windows example:
```bash
setx OPENAI_API_KEY "YOUR_API_KEY"
```

Then reopen the terminal before launching the app.

## Cost Optimization Strategy
This project keeps cost low by combining several design choices:
- a lower-cost model (`gpt-4o-mini`)
- short system instructions
- capped output length
- UI guidance encouraging short prompts
- API call only on button click

## Notes
- This project is intended as a portfolio prototype.
- It does not include a product database or retrieval pipeline.
- Product answers depend on general model knowledge unless connected to external data.

## License
This repository is released under an **All Rights Reserved** notice.
See `LICENSE.txt` and `NOTICE.txt` for details.
All Rights Reserved

Copyright (c) 2026 Yirang Jung

All rights reserved.

This project and its contents are the exclusive property of the author.
Unauthorized copying, modification, distribution, publication, sublicensing, or commercial use of this code, assets, documentation, or derived works, in whole or in part, is strictly prohibited without explicit prior written permission from the author.

All images and visual materials in this repository are protected by copyright. Unauthorized use, reproduction, or distribution is prohibited.
