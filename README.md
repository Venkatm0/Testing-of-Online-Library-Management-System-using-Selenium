Testing of Online Library Management System using Selenium


AIM:
To test a web-based Online Library Management System using Selenium WebDriver automation tool.
•	To understand Selenium WebDriver.
•	To automate browser actions.
•	To test Issue and Return functionality.
•	To validate dynamic status update of books.

TOOL & TECHNOLOGY USED:
•	Programming Language: Python
•	Automation Tool: Selenium WebDriver
•	IDE: VS Code
•	Browser: Google Chrome
•	Operating System: Windows

ABOUT SELENIUM:
Selenium is an open-source automation testing tool used for testing web applications. It supports multiple programming languages such as Python, Java, C#, and JavaScript.
Selenium WebDriver allows automation of browser actions like clicking buttons, entering text, and validating web elements automatically.

PROJECT DESCRIPTION:
A simple Online Library Management web application was developed using HTML and Flask (Python).
The application contains:
•	Book Name
•	Book Status Display
•	 Issue Book Button
•	Return Book Button
When the user clicks the “Issue Book” button, the book status changes to "Issued". When the “Return Book” button is clicked, the status changes back to "Available".

TEST SCENARIO:
1.	Open the Library web page.
2.	Click the “Issue Book” button.
3.	Verify that the book status changes to "Issued".
4.	Click the “Return Book” button.
5.	Validate that the status changes back to "Available".
6.	Validate that the status changes back to "Available".
7.	Close the browser.


TEST CASES:

TEST CASE ID	        DESCRIPTION      	            EXPECTED RESULT	              RESULT	            STATUS
TC01	                Open web page	                Page loads successfully	      Page loaded	        Pass
TC02	                Issue Book	                  Status changes to Issued	    Updated correctly	  Pass
TC03	                Return Book	                  Status changes to Available	  Updated correctly	  Pass

RESULT:
The Online Library Management System was successfully tested using Selenium WebDriver. The Issue and Return functionalities worked correctly, and the book status was updated as expected. All test cases passed successfully.
