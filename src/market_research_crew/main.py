import warnings
warnings.filterwarnings("ignore")

from market_research_crew.crew import MarketResearchCrew
def run():
    """
    Run the crew.
    """
    inputs = {
        'product_idea': 'An AI-driven platform that automates job applications while dynamically tailoring the user\'s resume to align with specific job descriptions.',
       
    }

    try:
        MarketResearchCrew().crew().kickoff(inputs=inputs)
    except Exception as e:
        raise Exception(f"An error occurred while running the crew: {e}")


