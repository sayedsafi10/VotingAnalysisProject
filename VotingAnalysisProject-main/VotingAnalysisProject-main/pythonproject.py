from classes.party import Party
from classes.constituency import Constituency
from classes.mp import Mp
import pandas as pd

FILE_PATH = "data/EditedData.csv"

# function which reads the csv file and creates objects
def load_data(file_path):
    try:
        # Attempt to read the CSV file with specified encoding
        data = pd.read_csv(file_path, encoding="Windows-1252")
    except FileNotFoundError:
        # Handle missing file errors gracefully
        print(f"Error: File '{file_path}' not found. Please check the file path and try again.")
        return {}, {}, []  # Return empty structures if file is not found

    # Initialize dictionaries and lists to store parsed data
    constituencies = {}
    parties = {}
    mps = []

    # List of party columns that have specific vote columns
    parties_with_columns = ["Con", "Lab", "LD", "RUK", "Green", "SNP", "PC", "DUP", "SF", "SDLP", "UUP", "APNI"]

    # All parties
    all_parties = {
        "Lab", "SNP", "Con", "RUK", "LD", "DUP", "SF", "SDLP",
        "Green", "PC", "Spk", "APNI", "TUV", "UUP", "Ind"
    }

    # Initialize Party objects for each party and add to the `parties` dictionary
    for party in all_parties:
        parties[party] = Party(name=party)

    # Iterate over each row in the dataset to populate constituencies, parties, and MPs
    for _, row in data.iterrows():
        # Extracting Constituency data
        constituency_name = row["Constituency name"]
        country = row["Country name"]
        electorate = row["Electorate"]
        valid_votes = row["Valid votes"]
        results = row["Result"]

        # Creating or fetching a Constituency object
        if constituency_name not in constituencies:
            constituencies[constituency_name] = Constituency(
                name=constituency_name,
                country=country,
                total_registered_voters=electorate,
                votes_cast=valid_votes,
                results=results
            )
        constituency = constituencies[constituency_name]  # Reference the relevant Constituency object

        # Extracting MP data
        mp_name = f"{row['Member first name']} {row['Member surname']}"
        party_name = row["First party"]   # MP's party
        gender = row["Member gender"]

        # Create MP object
        mp = Mp(
            name=mp_name,
            party=party_name,
            constituency=constituency_name,
            votes_received=0,  # I will sum votes below
            gender=gender
        )
        mps.append(mp)   # Add MP to the list of MPs

       #Link MP to Constituency and Party
        constituency.add_candidate(mp)  # Add MP to the relevant Constituency
        parties[party_name].add_mp(mp)  # Add MP to the relevant Party

        # Sum votes for each party with dedicated vote columns
        for party_column in parties_with_columns:
            if party_column in row:  # Check if the column exists in the dataset
                votes_received = row[party_column]
                if pd.notna(votes_received): # Only consider valid (non-null) vote counts
                    parties[party_column].add_votes(votes_received)  # Update party's total votes

        # Handle parties without dedicated vote columns (e.g., Ind, TUV, Spk)
        if 'Of which other winner' in row:
            other_winner_votes = row['Of which other winner']
            if pd.notna(other_winner_votes):  # Ensure the value is not null
                # Assign votes to "Ind", "TUV", or "Spk" parties based on "First party"
                if party_name in ["Ind", "TUV", "Spk"]:
                    if other_winner_votes > 0:  # Only consider positive vote counts
                        parties[party_name].add_votes(other_winner_votes)

        # Assign votes to MP's party (votes for the party in the "First party" column)
        if party_name in row:  # Check if the party column exists in the row
            mp_party_votes = row[party_name]  # Fetch votes directly from the column
            if pd.notna(mp_party_votes):  # Only consider valid (non-null) values
                mp.votes_received = mp_party_votes   # Assign votes to the MP
    # Return the structured data
    return constituencies, parties, mps

#The main menu function
def main_menu():
    # Load data for constituencies, parties, and MPs
    constituencies, parties, mps = load_data(FILE_PATH)
    while True:
        # Display the main menu options
        print("\nVoting Analysis Menu:")
        print("1. Explore Candidates")
        print("2. Explore Constituencies")
        print("3. Explore Parties")
        print("4. View Statistics")
        print("5. Exit")
        try:
            choice = int(input("Enter your choice: "))  # Get user input
            # Check the user's choice and call the appropriate function
            if choice == 1:
                explore_candidates(mps)   # Navigate to candidate submenu
            elif choice == 2:
                explore_constituencies(constituencies)   # Navigate to constituency submenu
            elif choice == 3:
                explore_parties(parties)  # Navigate to party submenu
            elif choice == 4:
                view_statistics(constituencies, parties, mps)   # Navigate to statistics submenu
            elif choice == 5:
                print("Exiting program.")
                break   # Exit the program
            else:
                print("Invalid choice. Please enter an number between 1 and 5!")  # Handle invalid numeric choices
        except ValueError:
            print("Invalid input. Please enter a valid number!")    # Handle non-numeric input


#candidate submenu
def explore_candidates(mps):
    while True:
        # Display the candidate menu options
        print("1. List all candidates")
        print("2. Search by name")
        print("3. Search by party")
        print("4. Search by constituency")
        print("5. Back to main menu")
        try:
            choice = int(input("Enter your choice: "))  # Get user input
            # Check the user's choice and call the appropriate function
            if choice == 1:
                list_all_candidates(mps)
            elif choice == 2:
                search_candidate_by_name(mps)
            elif choice == 3:
                search_candidate_by_party(mps)
            elif choice == 4:
                search_candidate_by_constituency(mps)
            elif choice == 5:
                break   # Exit the candidate menu and return to the main menu
            else:
                print("Invalid choice. Please enter an number between 1 and 5!")  # Handle invalid numeric choices
        except ValueError:
            print("Invalid input. Please enter a valid number!")   # Handle non-numeric input


#functions for the candidate submenu
def list_all_candidates(mps):  # Function which lists all candidates
    for mp in mps:   # Iterate through all MPs is the mps list
        print(mp)    # Print each MP's details

def search_candidate_by_name(mps):  # Function to search candidates by name
    name = input("Enter the name of the candidate: ").lower().strip()   # Get candidate name from user
    found = []  # Initialize a list to store found candidates
    for mp in mps:   # Iterate through MPs
        if name in mp.name.lower():   # Check if the name matches
            found.append(mp)  # Add matching MP to the list
    if found:
        for mp in found:
            print(mp)   # Print details of matching MPs
    else:
        print("No candidates found with that name.")   # Notify the user if no matches found

def search_candidate_by_party(mps):  # Function to search candidates by party
    party_name = input("Enter the name of the party: ").lower().strip()  # Get party name from user
    found = []    # Initialize a list to store found candidates
    for mp in mps:   # Iterate through MPs
        if party_name in mp.party.lower():   # Check if the party name matches
            found.append(mp)    # Add matching MP to the list
    if found:
        for mp in found:
            print(mp)  # Print details of matching MPs
    else:
        print("No candidates found with that party name.")   # Notify the user if no matches found

def search_candidate_by_constituency(mps): # Function to search candidates by constituency
    constituency_name = input("Enter the name of the constituency: ").lower().strip() # Get constituency name from user
    found = []   # Initialize a list to store found candidates
    for mp in mps:    # Iterate through MPs
        if constituency_name in mp.constituency.lower():   # Check if the constituency matches
            found.append(mp)   # Add matching MP to the list
    if found:
        for mp in found:
            print(mp)   # Print details of matching MPs
    else:
        print("No candidates found with that constituency name.")   # Notify the user if no matches found


#constituency submenu
def explore_constituencies(constituencies):
    while True:
        # Display constituency submenu options
        print("\nConstituencies Menu:")
        print("1. List All Constituencies")
        print("2. Search by Name")
        print("3. View Constituency Details")
        print("4. Back to Main Menu")

        try:
            choice = int(input("Enter your choice: "))   # Get user input
            # Check the user's choice and call the appropriate function
            if choice == 1:
                list_all_constituencies(constituencies)
            elif choice == 2:
                search_constituency_by_name(constituencies)
            elif choice == 3:
                view_constituency_details(constituencies)
            elif choice == 4:
                break   # Exit constituency submenu and return to main menu
            else:
                print("Invalid choice. Please choose a number between 1 and 4!")   # Handle invalid input
        except ValueError:
            print("Invalid input. Please enter a number!")   # Handle non-numeric input

#functions for constituency submenu
def list_all_constituencies(constituencies): # Function which lists all constituencies
    for constituency in constituencies:  # Iterate through all constituencies in the constituencies dictionary
        print(constituency)   # Print each constituency's name

def search_constituency_by_name(constituencies): # Function to search constituencies by name
    constituency_name = input("Enter the name of the constituency: ").lower().strip()  # Get constituency name from user
    found = []  # Initialize a list to store found constituencies
    for constituency in constituencies.values() :   # Iterate through constituencies
        if constituency_name in constituency.name.lower():  # Check if the name matches
            found.append(constituency)  # Add matching constituency to the list
    if found:
        for constituency in found:
            print(constituency)  # Print details of matching constituencies
    else:
        print("No constituencies found with that name.")   # Notify if no matches found


def view_constituency_details(constituencies):  # Function to view detailed constituency information
    name = input("Enter constituency name: ").lower().strip()   # Get constituency name from user
    matches = []    # Initialize a list to store matches
    for constituency in constituencies.values():   # Iterate through constituencies
        if name in constituency.name.lower():   # Check if the name matches
            matches.append(constituency)    # Add matching constituency to the list
    if matches:
        for constituency in matches:
            print(f"\nDetails for constituency: {constituency}")  # Print constituency details
            print("Candidates:")
            for candidate in constituency.candidates:   # Iterate through candidates
                print(f"- {candidate.name} ({candidate.party}) - {candidate.votes_received} votes")  # Print candidate details
    else:
        print(f"No constituencies found matching {name}")  # Notify the user if no matches found


#parties submenu
def explore_parties(parties):
    while True:
        # Display the parties menu options
        print("\nParties Menu:")
        print("1. List All Parties")
        print("2. View Total Votes for a Party")
        print("3. View MPs in a Party")
        print("4. Back to Main Menu")

        try:
            choice = int(input("Enter your choice: "))  # Get the user's choice
            # Check the user's choice and call the appropriate function
            if choice == 1:
                    list_all_parties(parties)
            elif choice == 2:
                    view_total_votes_for_party(parties)
            elif choice == 3:
                    view_mps_in_party(parties)
            elif choice == 4:
                break  # Exit party submenu and return to main menu
            else:
                print("Invalid choice. Please choose a number between 1 and 4!")  # Handle invalid numeric choices
        except ValueError:
            print("Invalid input. Please enter a number!")  # Handle non-numeric input

#functions for parties submenu
def list_all_parties(parties):  # Function to list all parties
    for party in parties:  # Iterate through all parties
        print(party)  # Display the name of each party

def view_total_votes_for_party(parties):  # Function to view the total votes for a specific party
    party_name = input("Enter the party name: ").lower().strip()   # Get the party name from the user
    matches = []   # List to store matching parties
    for party in parties.values():
        if party_name in party.name.lower():  # Check if the party name matches
            matches.append(party)   # Add matching party to the list
    if matches:
        for party in matches:
            print(party)    # Display details of the matching party
    else:
        print(f"No parties found matching {party_name}.")   # Notify the user if no match is found

def view_mps_in_party(parties):   # Function to view MPs in a specific party
    party_name = input("Enter the party name: ").lower().strip()  # Get the party name from the user
    matches = []   # List to store matching parties
    for party in parties.values():
        if party_name in party.name.lower():   # Check if the party name matches
            matches.append(party)    # Add matching party to the list
    if matches:
        for party in matches:
            print(f"\n Mps in {party.name}:")   # Display the name of the party
            for mp in party.mps:    # Iterate through the MPs in the party
                print(f"- {mp.name} ({mp.constituency}) - {mp.votes_received} votes")  # Display MP details
    else:
        print(f"No parties found matching {party_name}.")  # Notify the user if no match is found


#statistics submenu
def view_statistics(constituencies, parties, mps):
    while True:
        # Display the statistics menu options
        print("\nStatistics Menu:")
        print("1. View Overall Voter Turnout")
        print("2. View Party Vote Percentages")
        print("3. View Gender Breakdown")
        print("4. View Gender Representation by Party")
        print("5. View Election Results for a constituency")
        print("6. View Election Results for a country")
        print("7. View Average Votes per Constituency")
        print("8. View Average Percentage Votes per Candidate")
        print("9. Back to Main Menu")

        try:
            choice = int(input("Enter your choice: "))  # Get the user's choice
            # Check the user's choice and call the appropriate function
            if choice == 1:
                calculate_overall_turnout(constituencies)
            elif choice == 2:
                calculate_party_vote_percentage(parties, constituencies)
            elif choice == 3:
                calculate_gender_breakdown(mps)
            elif choice == 4:
                calculate_gender_representation_by_party(parties)
            elif choice == 5:
                display_election_results_for_specific_constituency(constituencies)
            elif choice == 6:
                display_election_results_for_specific_country(constituencies)
            elif choice == 7:
                calculate_average_votes(constituencies)
            elif choice == 8:
                calculate_average_percentage_votes_per_candidate(constituencies)
            elif choice == 9:
                break  # Exit the statistics menu and return to the main menu
            else:
                print("Invalid choice. Please choose a number between 1 and 9!") # Handle invalid numeric choices
        except ValueError:
            print("Invalid input. Please enter a number!")   # Handle non-numeric input

#functions for statistics submenu
def calculate_overall_turnout(constituencies):
    # This function calculates the overall voter turnout across all constituencies.
    total_votes_cast = 0 # To store the total number of votes cast across all constituencies
    total_electorate = 0 # To store the total number of registered voters across all constituencies

    for constituency in constituencies.values():
        total_votes_cast += constituency.votes_cast # Add the votes cast in the current constituency
        total_electorate += constituency.total_registered_voters  # Add the registered voters in the current constituency

    turnout_percentage = (total_votes_cast / total_electorate) * 100 # Calculate the turnout percentage
    result = (f"\nTotal votes cast: {total_votes_cast}"
              f"\nTotal electorate: {total_electorate}"
              f"\nOverall Voter Turnout: {turnout_percentage:.2f}%")
    print(result) # Display the result
    save_to_file("StatisticsViewed.txt", result + "\n") # Save the result to the file

def calculate_party_vote_percentage(parties, constituencies):
    # This function calculates what percentage of the total valid votes each party received.
    total_valid_votes = sum(c.votes_cast for c in constituencies.values()) # Calculate the total valid votes
    for name, party in parties.items():
        percentage = (party.total_votes / total_valid_votes) * 100  # Calculate the percentage of votes for each party
        result = f"\n{name}: {percentage:.2f}%"  # Format the result
        print(result)  # Display the result
        save_to_file("StatisticsViewed.txt", result + "\n")  # Save the result to the file

def calculate_gender_breakdown(mps):
    # This function counts the number of male and female MPs.
    male = 0  # Counter for male MPs
    female = 0  # Counter for female MPs
    for mp in mps:
        gender = mp.gender   # Check the gender of the current MP
        if gender == "Male":
            male += 1    # Increment male counter
        if gender == "Female":
            female += 1    # Increment female counter
    result =  (f"\nGender Breakdown: "
               f"\nMale mps: {male}"
               f"\nFemale mps: {female}")
    print(result)  # Display the result
    save_to_file("StatisticsViewed.txt", result + "\n") # Save the result to the file

def calculate_gender_representation_by_party(parties):
    # This function calculates how many male and female MPs each party has.
    for party in parties.values():
        male = sum(1 for mp in party.mps if mp.gender == "Male") # Count male MPs in the party
        female = sum(1 for mp in party.mps if mp.gender == "Female") # Count female MPs in the party
        result = f"\n{party.name}: Male MPs: {male}, Female MPs: {female}"
        print(result) # Display the result
        save_to_file("StatisticsViewed.txt", result + "\n") # Save the result to the file

def display_election_results_for_specific_constituency(constituencies):
    constituency_name = input("Enter the name of the constituency: ").lower().strip() # Get the constituency name from the user
    found = [] # List to store matching constituencies
    for constituency in constituencies.values():
        if constituency_name in constituency.name.lower(): # Check if the name matches
            found.append(constituency) # Add to the list of found constituencies
    if found:
        for constituency in found:
            result = f"\n{constituency.name}: {constituency.results}" # Format the results
            print(result) # Display the result
            save_to_file("StatisticsViewed.txt", result + "\n") # Save the result to the file
    else:
        print("No constituencies found with that name.") # Notify user if no match is found

def display_election_results_for_specific_country(constituencies):
    country_name = input("Enter the name of the country: ").lower().strip() # Get the country name from the user
    found = []  # List to store matching constituencies
    for country in constituencies.values():
        if country_name in country.country.lower(): # Check if the country matches
            found.append(country)  # Add to the list of found constituencies
    if found:
        for constituency in found:
            result = f"\n{constituency.name}: {constituency.results}" # Format the results
            print(result) # Display the result
            save_to_file("StatisticsViewed.txt", result + "\n") # Save the result to the file
    else:
        print("No country found with that name.") # Notify user if no match is found

def calculate_average_votes(constituencies):
    total_votes = sum(c.votes_cast for c in constituencies.values()) # Sum all votes cast across constituencies
    avg_votes = total_votes / len(constituencies)  # Calculate the average
    result = f"\nAverage votes per constituency: {int(avg_votes)}"
    print(result)  # Display the result
    save_to_file("StatisticsViewed.txt", result + "\n") # Save the result to the file

def calculate_average_percentage_votes_per_candidate(constituencies):
    total_percentage = 0 # To store the sum of vote percentages
    count = 0 # To count the number of candidates
    for constituency in constituencies.values():
        for mp in constituency.candidates:
            percentage = (mp.votes_received / constituency.votes_cast) * 100 # Calculate the candidate's vote percentage
            total_percentage += percentage  # Add to the total percentage
            count += 1  # Increment the candidate count
    if count > 0:
        average_percentage = total_percentage / count # Calculate the average percentage
        result = f"\nAverage percentage votes per candidate: {average_percentage:.2f}%"
        print(result)  # Display the result
        save_to_file("StatisticsViewed.txt", result + "\n") # Save the result to the file
    else:
        print("No candidates to calculate average percentage.") # Notify the user if there are no candidates

#function to save statistics to file
def save_to_file(filename, content):
    # Opens a file in append mode and writes the content into it
    with open(filename, "a") as file:
        file.write(content)

if __name__ == "__main__":
    main_menu()


