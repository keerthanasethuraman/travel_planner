from dotenv import load_dotenv
load_dotenv()
from crewai import Agent, Task, Crew,LLM
#Step1: LLM Creation--Brain
brain=LLM(model="gpt-4o-mini")
#Step2: Agent Creation
agent=Agent(role="Tour Planner",
            goal="Helps people in organising their Travel or Tour to the cities they want to explore",
            backstory="You love to explore places, who travelled solo many countries especially Europe and you know everything about the places",
            llm=brain,
            verbose=True)
print("Lets create a Custom plan for your Tour..")
#User Prompt--Perception
city=input("Enter the country/cities you want to visit:")
days=input("Number of days you wish to plan:")
#Step4: Create Task--Action
create_plan=Task(description=f"Create a {days} days Itinerary to visit {city} suggest 3 places only to visit in each city",
                 expected_output="Bulleted points with precise information about the cities or places to visit in sequential order of days",
                 agent=agent)
#Step5: Run Task
crew=Crew(agents=[agent],tasks=[create_plan])
result=crew.kickoff()
print(result)
print("See you!!")

 