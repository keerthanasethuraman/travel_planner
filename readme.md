# CrewAI Travel Planner

A command-line travel-planning assignment built with CrewAI. The user enters a destination and trip duration, and a Travel Planner agent creates a day-by-day itinerary suggesting three places to visit in each city.

## What It Demonstrates

- Creating a CrewAI `Agent` with a role, goal, backstory, and language model.
- Defining one `Task` for the agent.
- Creating a `Crew` with that agent and task.
- Running the crew with `crew.kickoff()` and printing the result.

## Requirements

- Python
- CrewAI and its OpenAI model integration
- An OpenAI API key available to the process

Install the packages used by the script:

```bash
pip install crewai crewai-tools python-dotenv
```

Set `OPENAI_API_KEY` in your environment or in a local `.env` file in this directory. The script calls `load_dotenv()` to load local environment variables. Do not commit API keys.

## Run

From this directory, run:

```bash
python travel_planner.py
```

Enter the destination and number of days when prompted. The agent uses the `gpt-4o-mini` model and returns the itinerary in the terminal.

## Project Files

| File | Description |
|---|---|
| `travel_planner.py` | Collects user input, defines the agent and task, runs the crew, and prints the result |
| `requirements.txt` | Lists the project's CrewAI installation command |
| `.env` | Local environment variables, such as the OpenAI API key; keep this private |
