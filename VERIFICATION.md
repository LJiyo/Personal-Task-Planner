This file is a log of my own ideas and design decisions, how I verify them with AI (Claude in this case), and how I check its output on sections its helped me with.

# Idea: A User Story only counts as done if it passes tests, so a workflow for CI and Testing should exist first.
## clean_text() and Tests with PyTest, 12/29/2026
- **Who did what:** I wrote the function and tests, and Claude reviewed them and gave hints. Claude also supplied ther function: format_item() and its first test, as well as the CI workflow so far in the .yml file.  
- **What I asked for:** How to begin writing tests for PyTest and what those tests should be about.
- **What I checked:** I checked PyTest and Python docs for relevant functions such as str.strip() and an intro to creating tests for PyTest. I also checked the answers Claude gave me in my debugging for consistency with what it claims is the expected output. As Claude created the .yml file for me, I had to make sure that the tests after each push showed the correct outputs and understood each line.
- **What was wrong or surprising:** "return" was used instead of "raise" which meant that the expected "ValueError"s were never really returned as errors, Python treats empty strings as False under boolean type .
- **What I changed, rejected or rewrote, and why:** Python treating empty strings of bool type as False helped simplify the logic for how to treat text passed from str.strip() into: "if bool(stripped_text) == False:", instead of the initial direction of checking if there were remaining whitespaces + whether the remaining characters contained alphanumeric ones via "isspace()" and "isalnum()". I also made deliberate changes to the expected output from format_item() to test that the GitHub Actions Workflow worked and gave an error when broken.
- **What I'm still unsure about:** How to create and run tests for future cases beyond text format, but this start helped a lot in familiarising myself with it.

# Idea: An idea needs a place to be stored and it cannot be empty.
## Save Ideas to a Database and Read Them Back, 12/30/2026
- **Who did what:** Claude helped me define the tests and provided an example of how to write them using a books example while also giving me hints when I asked for review on parts that I was stuck on/needed verification. I wrote storage.py and its tests in test_storage.py based on this example.
- **What I asked for:** Saving ideas to a local database, and help with the reopening database (for data persistence) test when I got stuck.
- **What I checked:** I ran pytest on each test I wrote and debugged with its error messages to find the cause. I also looked at introduction tutorials on both Python's sqlite3 and the PyTest docs. During debugging, I also checked the effects of removing/altering certain lines of code such as "conn.commit()" to verify data persistence in the "reopening" test.
- **What was wrong or surprising:** The INSERT statement had an error claiming it had only 1 value for 2 columns and some variable names were too ambiguous (found out via test failures).
 - In one debugging moment, add_item() was saving the text BEFORE it went through cleaning but the tests didn't catch it as my example text had no extra spaces i.e. "xyz" versus "  xyz  ". Claude spotted this for me when I attempted to proceed to the next set of test-writing. 
 - The "reopening" test failed with "Cannot operate on a clsoed database". I was unsure whether it was because the database file had been deleted or just not reconnected to because of the "tmp_path" pytest provides. I asked Claude for help at this point and learned that it was a reconnection issue rather than data deletion for that program instance.
- **What I changed, rejected or rewrote, and why:** I saved and used the cleaned text for add_item() and added an extra test with extra spaces e.g. "  xyz  ". Renamed ambigouous variables such as "notes" to "inbox" and date to "saved_on" (for future consistency with future user stories such as due dates), and I refactored the way I wrote dates to be year-first so they sort correctly.
- **What I'm still unsure about:** I recall attempting to resolve my database reconnection issue with the same line of code Claude had given me, but for some reason it didn't work at the time. I looked at the docs for guidance on whether a function such as *.open() existed for the connection object, HOW it works etc. Also, the docs have taught me that a "cursor" object can be created for the connection string, but I am still unsure of when it would be useful or necessary as the docs themselves say that the "cursor" object can sometimes be "superfluous" when the connection object itself can already implicitly run certain functions like "execute()" or "close()" - although they return a different object in doing so for it to work implicitly.


## Put the 'plan add' and 'plan inbox' Commands on Top, 12/30/2026
- **Who did what:** 
- **What I asked for:** 
- **What I checked:**
- **What was wrong or surprising:** 
- **What I changed, rejected or rewrote, and why:** 
- **What I'm still unsure about:** 

## [Title], [Date]
- **Who did what:** 
- **What I asked for:** 
- **What I checked:**
- **What was wrong or surprising:** 
- **What I changed, rejected or rewrote, and why:** 
- **What I'm still unsure about:** 
