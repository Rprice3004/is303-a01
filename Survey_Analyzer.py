'''
Rachel Price
IS 303 - A01

Survey Analyzer
This program computes the average of a set of survey ratings

Inputs:
- Survey topic (string)
- Number of respondents (integer)
- Total of all ratings (float)

Processes:
- Convert number of respondents and total of all ratings to numbers
- Average rating = total of all ratings / number of respondents

Outputs:
- Survey topic name (string)
- Average rating (float)

'''

survey_topic = input("What is the survey topic? ")
num_respondents = int(input("How many respondents participated in the survey? "))
total_ratings = float(input("What is the total of all ratings? "))

if num_respondents == 0:
    print("Error: Number of respondents cannot be zero.")
else:
    average_rating = total_ratings / num_respondents
    print(f"Survey Topic: {survey_topic}")
    print(f"Average Rating: {average_rating:.2f}")