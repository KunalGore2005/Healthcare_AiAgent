# Healthcare AI Agent

A conversational AI-powered healthcare assistant built with Google's Gemini API. This agent provides helpful health suggestions, asks clarifying questions about symptoms, and offers practical advice for common health concerns.

## What is the Healthcare AI Agent?

The Healthcare AI Agent is an intelligent conversational system that leverages Google's Gemini generative AI model to provide health-related information and suggestions. It maintains conversation history to provide context-aware responses and stores all interactions in a local memory file for continuity across sessions.

**Important Disclaimer:** This is an AI assistant, not a licensed medical professional. Always consult with a qualified healthcare provider for serious medical conditions, emergencies, or professional medical advice.

## Features

- **Conversational Interface**: Interactive command-line chat interface for natural health-related conversations
- **AI-Powered Responses**: Uses Google Gemini Flash model for intelligent, context-aware responses
- **Persistent Memory**: Stores conversation history in JSON format for session continuity
- **Symptom Analysis**: Asks clarifying questions about symptoms to provide better suggestions
- **Safety Guidelines**: Built-in warnings for severe or life-threatening symptoms with emergency advice
- **Context Awareness**: Maintains full conversation history to provide personalized responses
- **Easy Commands**: Support for utility commands like 'clear' to reset conversation history and 'exit' to quit

## Dependencies

The project requires the following Python packages:

- **google-generativeai** (v0.8.2): Official Google API client for accessing Gemini models
- **python-dotenv** (v1.0.1): For loading environment variables from .env files

## Prerequisites

Before installing the Healthcare AI Agent, ensure you have:

- Python 3.8 or higher installed on your system
- A Google Gemini API key (get one from [Google AI Studio](https://aistudio.google.com/app/apikey))
- pip (Python package manager)

## Installation

Follow these step-by-step instructions to set up and run the Healthcare AI Agent:

### Step 1: Clone or Download the Project

Navigate to your desired directory and obtain the project files.

### Step 2: Create a Virtual Environment (Optional but Recommended)

```bash
python -m venv venv
```

Activate the virtual environment:

**On Windows:**
```bash
venv\Scripts\activate
```

**On macOS/Linux:**
```bash
source venv/bin/activate
```

### Step 3: Install Dependencies

Navigate to the project directory and install all required packages:

```bash
pip install -r requirements.txt
```

### Step 4: Set Up Environment Variables

1. Create a `.env` file in the project root directory
2. Add your Google Gemini API key to the `.env` file:

```
GEMINI_API_KEY=your_actual_api_key_here
```

Replace `your_actual_api_key_here` with your actual API key obtained from [Google AI Studio](https://aistudio.google.com/app/apikey).

**Example .env file:**
```
GEMINI_API_KEY=AIzaSyDXxxxxxxxxxxxxxxxxxxxxxxxxxxx
```

## How to Run

Once installation and setup are complete, run the Healthcare AI Agent with:

```bash
python healthcare_agent.py
```

You should see the following output:
```
==================================================
=== Healthcare AI Agent Started ===
Disclaimer: This is an AI. Always consult a doctor for medical advice.
Type 'exit' to quit or 'clear' to clear history.
==================================================
```

### Usage Instructions

1. **Ask a Question**: Type your health-related question or symptom description and press Enter
   ```
   You: I have a headache and feel dizzy
   ```

2. **Receive AI Response**: The AI will provide suggestions and ask clarifying questions if needed
   ```
   Healthcare AI: I'm sorry to hear you're experiencing these symptoms...
   ```

3. **Continue Conversation**: Keep asking questions or providing additional information for context-aware responses

4. **Clear History**: Type `clear` to reset the conversation memory
   ```
   You: clear
   ```

5. **Exit the Application**: Type `exit` or `quit` to close the application
   ```
   You: exit
   ```

## File Structure

- **healthcare_agent.py**: Main application file containing the AI agent logic and conversation interface
- **list_models.py**: Utility script to list available Gemini models
- **memory.json**: Stores conversation history and context between sessions
- **requirements.txt**: Python package dependencies
- **.env**: Environment configuration file (create this, do not include in version control)

## Configuration

### System Prompt

The Healthcare AI Agent uses a predefined system prompt that:
- Establishes the AI as a Healthcare Assistant
- Enforces important medical disclaimers
- Defines guidelines for safe and helpful responses
- Includes emergency protocols for severe symptoms

You can customize the system prompt by editing the `SYSTEM_PROMPT` variable in `healthcare_agent.py`.

## Troubleshooting

### Error: "GEMINI_API_KEY not found"
- Ensure you've created a `.env` file in the project root directory
- Verify that your API key is correctly entered in the `.env` file
- Make sure there are no extra spaces or quotes around the API key

### Error: "Module not found: google.generativeai"
- Run `pip install -r requirements.txt` to install all dependencies
- Ensure your virtual environment is activated (if using one)

### No Response from AI
- Check your internet connection
- Verify your API key is valid and has sufficient quota
- Check Google AI Studio for any API usage limits

## Example Interaction

```
==================================================
=== Healthcare AI Agent Started ===
Disclaimer: This is an AI. Always consult a doctor for medical advice.
Type 'exit' to quit or 'clear' to clear history.
==================================================

You: I've been coughing for 3 days and have a sore throat

Healthcare AI: I'm sorry to hear you're experiencing these symptoms. Based on what you've described, it sounds like you might have a common cold or mild flu. Here are some suggestions:

1. Rest: Make sure you're getting plenty of sleep to help your immune system fight the infection.
2. Stay hydrated: Drink plenty of water, warm tea with honey, or warm lemon water.
3. Soothe your throat: Try throat lozenges, gargle with salt water, or consume warm liquids.
4. Over-the-counter remedies: Consider cough syrup or throat lozenges available at pharmacies.

However, if your symptoms worsen or persist beyond 7-10 days, or if you develop a high fever (over 103°F/39.4°C), please consult a doctor.

You: Thank you, any other suggestions?

Healthcare AI: Absolutely! Here are a few additional tips...
```

## API Information

This project uses the **Google Gemini API** with the following model:
- **Model**: gemini-flash-latest (Latest available Gemini Flash model)

For more information about available models, run:
```bash
python list_models.py
```

## Privacy & Security

- **Local Storage**: Conversation history is stored locally in `memory.json`
- **API Key Security**: Never commit your `.env` file to version control
- **No Cloud Storage**: Conversations are not stored on external servers beyond the Gemini API call
- **Data Retention**: Delete `memory.json` anytime to clear conversation history

## Limitations

- This is an AI assistant and cannot replace professional medical diagnosis
- Responses are based on general health knowledge and common conditions
- Severe or life-threatening symptoms require immediate emergency care
- The AI may not have information about very rare or specific medical conditions

## Getting Help

If you encounter issues:
1. Check the Troubleshooting section above
2. Verify your `.env` file configuration
3. Ensure all dependencies are installed with `pip install -r requirements.txt`
4. Test your API key using the `list_models.py` script

## License

Please refer to your project's license file for usage rights and restrictions.

## Contributing

Feel free to contribute improvements, bug fixes, or enhancements to the project!

---

**Disclaimer**: This Healthcare AI Agent is for informational purposes only. It is not a substitute for professional medical advice, diagnosis, or treatment. Always consult with a licensed healthcare professional for medical concerns.
