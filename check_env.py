try:
    import crewai
    print(f"CrewAI version: {crewai.__version__}")
except ImportError:
    print("CrewAI not installed")
except Exception as e:
    print(f"Error: {e}")
