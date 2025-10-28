# VotingAnalysisProject
- Development of the project for the main assessment.
- Made classes for mp, party and constituency.
- Will import the classes in the main file and test if they work as expected.
- Tested the classes and Output confirms all classes (Mp, Party, and Constituency) are functioning as intended.
- Will try loading the data from the csv file next.
- I used pandas (learned from W3Schools and YouTube) to print the first 5 rows of the CSV file and fixed an encoding issue by adding encoding='Windows-1252'.
- I will create and test class objects to validate functionality and ensure proper interactions.
- Successfully created and tested class objects for each of the classes.
- I will start working on a multi-level menu system with submenus for each option for easy navigation of program features.
- Created a main menu function which calls specific functions based on the input.
- Will start working on the functions which the menu calls. The structure(loop) of the main menu has made this easy.
- Successfully created functions for all the submenus. These submenus also have their own functions which I will work on later.
- Created a function which loads data and initializes objects. Now I can work on the functions of the submenus.
- Implemented all functions for the options of "explore_candidates" submenu.
- Implemented all functions for the options of "explore_constituencies" submenu.
- Implemented all functions for the options of "explore_parties" submenu.
- Fixed assigning 0 votes to parties with no columns. Program will assign votes from "All other candidates" column.
- Updated mp class so it includes gender attribute.
- Updated "load_data" function so it extracts values from the "Members gender" column.
- Updated constituency class so it includes results attribute.
- Implemented all functions for the options of "view_statistics" submenu. Will change this submenu to show different options than the current options.
- Parties with no columns now take votes from "Of which other winner" column. I found out this was supposed to be the case in the lecture.
- Put try except for loading csv file. Faced an issue. Fixed it by reurning empty list and dictionaries.
- Implemented all functions for the options of "view_statistics" submenu. Faced issues which I will put in the testing table.
- Created a function to save statistics in a file and updated the statistics functions so that they call this function and write to a file.
- I realized I was incorrectly calculating votes for parties in the "load_data" function. Faced issues which I will put in the testing table.
- Put comments for all the functions and code.
- Added my class diagrams and table of tests to the repo.


- Evaluation:
- What went well:
- The class structure was effective and functioned as intended.
- The design of the main menu function allowed for easy implementation of a multi-menu system.
- Statistics were successfully saved to a file, and data was only saved after the user had viewed the statistics, ensuring efficient data management.
- Storing constituency and party objects in dictionaries, along with MP objects in lists, simplified the process of creating functions (e.g., listing all parties).
- Error handling was robust, and the system handled unexpected inputs gracefully.
- The CSV file was read correctly and the data was processed without issues.

- What could be improved:
- The "load data" function could be optimized for better usability:
-- The code for summing votes and linking MPs to constituencies and parties could be split into smaller functions to make it easier to manage.
-- Refactoring the function into smaller parts would make it easier to understand, debug, and maintain in the long term.
- I should have recorded more failed attempts, as I mostly committed after fixing issues.
- Including comments while writing functions would improve code clarity, rather than adding them at the end.
  
