Smart Waste Scheduler and Tracker
Basic Details
Team Name: Glitch
Team Members
Member 1: Nandana Rajeev - Muthoot Institute of Technology and Science
Member 2: Sanamaria Varghese- Muthoot Institute of Technology and Science
https://smart-waste-website-1.onrender.com

Project Description
The Smart Waste Scheduler and Tracker is an intelligent urban waste management system designed to tackle inefficiencies in municipal waste collection. Many cities, including Kochi and Bengaluru, face irregular garbage collection schedules, overflowing bins, and limited real-time monitoring. This causes environmental pollution, health hazards, and citizen dissatisfaction.

The Problem statement
Urban municipalities face irregular and inefficient waste collection, leading to overflowing bins, environmental pollution, health hazards, and low citizen satisfaction due to lack of real-time monitoring, predictive scheduling, and transparency in waste management."

The Solution
"Smart Waste Scheduler and Tracker uses IoT sensors and AI to monitor bin levels, schedule pickups dynamically, and optimize garbage truck routes. Citizens get real-time updates via a mobile app, while authorities manage operations through a web dashboard, ensuring efficient, clean, and transparent waste management."

Technical Details
Technologies/Components Used
For Software:1. Backend
Framework: Python Flask
Database: SQLite
Frontend Technologies: HTML, CSS, JavaScript

Languages used:  JavaScript, Python, HTML,CSS
Frameworks used: Python Flask,SQLite,Random Forest,HTML,CSS,Javascript
Libraries :Pandas,scikit-learn,Numpy,Joblib,Pickle
Tools used:  VS Code, Git,flask,python,GitHub,SQLLite,HTML,CSS,JavaScript,Numpy,Pandas,Scikit-Learn
For Hardware:NIL
Main components: [List main components]
Specifications: [Technical specifications]
Tools required: [List tools needed]
Features
List the key features of your project:

Feature 1: Real-Time Bin Monitoring--Displays simulated bin fill levels and status (empty, partially full, full) on the dashboard.
Feature 2:Predictive Scheduling--Uses Python functions/ML to predict which bins will reach full capacity and recommends optimized pickup schedules.
Feature 3:Truck Route Optimization--Calculates shortest/fuel-efficient routes for garbage trucks based on simulated locations and bin data.

Uses Python functions/ML to predict which bins will reach full capacity and recommends optimized pickup schedules.
Displays simulated bin fill levels and status (empty, partially full, full) on the dashboard.
Feature 2: Real-Time Bin Monitoring
Displays simulated bin fill levels and status (empty, partially full, full) on the dashboard.
Feature 3: Predictive Scheduling
Uses Python functions and ML algorithms to predict which bins will reach full capacity and recommends optimized pickup schedule
Feature 4: Complaint Management
Logs citizen complaints and displays them on the dashboard for authorities to track and resolve.
Implementation
For Software:
Installation
pip install flask
pip install pandas
pip install numpy
pip install scikit-learn
pip install joblib
Run
# Run the Flask backend
python app.py
For Hardware:
Components Required:NIL
[List all components needed with specifications]

Circuit Setup
[Explain how to set up the circuit]

Project Documentation
For Software:
Screenshots (Add at least 3)
!<img width="1365" height="671" alt="image" src="https://github.com/user-attachments/assets/ab3bbe0b-82eb-41be-b86f-b9c19ff6746e" />
(Add screenshot 1 here with proper name) Add caption explaining what this shows

<img width="1292" height="620" alt="image" src="https://github.com/user-attachments/assets/f6f5de25-6c14-4930-ab31-a1ae3c4085e6" />
](Add screenshot 2 here with proper name) Add caption explaining what this shows

![](<img width="539" height="683" alt="image" src="https://github.com/user-attachments/assets/5fb270ae-18eb-4ff7-b900-913ee2f4f2e1" />
) Add caption explaining what this shows

Diagrams
System Architecture:
Architecture Diagram Explain your system architecture - components, data flow, tech stack interaction:Simulated Data: Represents bin fill levels, truck locations, and complaints.
Flask Backend: Processes the data, runs predictive scheduling and route optimization algorithms.
SQLite Database: Stores bin, truck, complaint, and schedule data.
ML/Predictive Functions: Predict which bins will reach full capacity and optimize pickup routes.
Dashboard: Displays real-time bin statuses, truck routes, complaints, and analytics to municipal authorities.

Application Workflow:The system continuously simulates bin and truck data, processes it via Flask and Python functions, updates the SQLite database, and presents it on the dashboard.
Authorities can monitor real-time status, optimize routes, and resolve complaints efficiently.

Workflow Add caption explaining your workflow
The system continuously simulates bin and truck data, processes it via Flask and Python functions, updates the SQLite database, and presents it on the dashboard.
Authorities can monitor real-time status, optimize routes, and resolve complaints efficiently.
For Hardware:NIL
Schematic & Circuit
![Circuit](Add your circuit diagram here) Add caption explaining connections

![Schematic](Add your schematic diagram here) Add caption explaining the schematic

Build Photos
![Team](Add photo of your team here)

![Components](Add photo of your components here) List out all components shown

![Build](Add photos of build process here) Explain the build steps

![Final](Add photo of final product here) Explain the final build

Additional Documentation
For Web Projects with Backend:
API Documentation
Base URL: http://127.0.0.1:5000
Get All Bin Data
Endpoint: GET /api/bins
Description:
Fetches the list of all bins with their fill levels, location, and type.
Parameters:None
Endpoints
Parameters:
param1 (string): [Description]
param2 (integer): [Description]
{
  "status": "success",
  "data": [
    {
      "bin_id": "B101",
      "location": "Sector 5, Kochi",
      "fill_level": 72,
      "type": "dry"
    },
    {
      "bin_id": "B102",
      "location": "Sector 6, Kochi",
      "fill_level": 45,
      "type": "wet"
    }
  ]
}
2. POST /api/bins
Description:
Adds a new bin or updates the data of an existing bin.
Request Body:

{
  "bin_id": "B101",
  "location": "Sector 5, Kochi",
  "fill_level": 80,
  "type": "dry"
}

Response:

{
  "status": "success",
  "message": "Bin data added/updated successfully"
}
3. POST /api/complaints

Description:
Registers a citizen complaint about overflowing bins or missed pickups.

Request Body:

{
  "user_id": "U305",
  "location": "Sector 7, Kochi",
  "complaint_type": "overflowing_bin",
  "timestamp": "2026-02-21T10:30:00"
}
Response:
{
  "status": "success",
  "message": "Complaint registered successfully"
}
4. GET /api/predictions
Description:
Returns the list of bins predicted to reach full capacity soon along with recommended pickup schedules and assigned trucks.
Parameters:
None
Response:
{
  "status": "success",
  "data": [
    {
      "bin_id": "B101",
      "predicted_fill_level": 95,
      "pickup_time": "2026-02-21T15:00:00",
      "assigned_truck": "T12"
    }
  ]
}

This answers the questions you mentioned:

Description → what the endpoint does

Parameters / Request Body → what inputs it requires

Response → the JSON returned by the API

If you want, I can make a complete table with all endpoints, descriptions, parameters, request/response examples in one place — perfect for report or documentation.

Do you want me to do that?

Description: [What it does]
Request Body:
{
  "field1": "value1",
  "field2": "value2"
}
Response:
{
  "status": "success",
  "message": "Operation completed"
}
[Add more endpoints as needed...]

For Mobile Apps:
App Flow Diagram
App Flow Explain the user flow through your application

Installation Guide
For Android (APK):

Download the APK from [Release Link]
Enable "Install from Unknown Sources" in your device settings:
Go to Settings > Security
Enable "Unknown Sources"
Open the downloaded APK file
Follow the installation prompts
Open the app and enjoy!
For iOS (IPA) - TestFlight:

Download TestFlight from the App Store
Open this TestFlight link: [Your TestFlight Link]
Click "Install" or "Accept"
Wait for the app to install
Open the app from your home screen
Building from Source:

# For Android
flutter build apk
# or
./gradlew assembleDebug

# For iOS
flutter build ios
# or
xcodebuild -workspace App.xcworkspace -scheme App -configuration Debug
For Hardware Projects:
Bill of Materials (BOM)
Component	Quantity	Specifications	Price	Link/Source
Arduino Uno	1	ATmega328P, 16MHz	₹450	[Link]
LED	5	Red, 5mm, 20mA	₹5 each	[Link]
Resistor	5	220Ω, 1/4W	₹1 each	[Link]
Breadboard	1	830 points	₹100	[Link]
Jumper Wires	20	Male-to-Male	₹50	[Link]
[Add more...]				
Total Estimated Cost: ₹[Amount]

Assembly Instructions
Step 1: Prepare Components

Gather all components listed in the BOM
Check component specifications
Prepare your workspace Step 1 Caption: All components laid out
Step 2: Build the Power Supply

Connect the power rails on the breadboard
Connect Arduino 5V to breadboard positive rail
Connect Arduino GND to breadboard negative rail Step 2 Caption: Power connections completed
Step 3: Add Components

Place LEDs on breadboard
Connect resistors in series with LEDs
Connect LED cathodes to GND
Connect LED anodes to Arduino digital pins (2-6) Step 3 Caption: LED circuit assembled
Step 4: [Continue for all steps...]

Final Assembly: Final Build Caption: Completed project ready for testing

For Scripts/CLI Tools:
Command Reference
Basic Usage:

python script.py [options] [arguments]
Available Commands:

command1 [args] - Description of what command1 does
command2 [args] - Description of what command2 does
command3 [args] - Description of what command3 does
Options:

-h, --help - Show help message and exit
-v, --verbose - Enable verbose output
-o, --output FILE - Specify output file path
-c, --config FILE - Specify configuration file
--version - Show version information
Examples:

# Example 1: Basic usage
python script.py input.txt

# Example 2: With verbose output
python script.py -v input.txt

# Example 3: Specify output file
python script.py -o output.txt input.txt

# Example 4: Using configuration
python script.py -c config.json --verbose input.txt
Demo Output
Example 1: Basic Processing

Input:

This is a sample input file
with multiple lines of text
for demonstration purposes
Command:

python script.py sample.txt
Output:

Processing: sample.txt
Lines processed: 3
Characters counted: 86
Status: Success
Output saved to: output.txt
Example 2: Advanced Usage

Input:

{
  "name": "test",
  "value": 123
}
Command:

python script.py -v --format json data.json
Output:

[VERBOSE] Loading configuration...
[VERBOSE] Parsing JSON input...
[VERBOSE] Processing data...
{
  "status": "success",
  "processed": true,
  "result": {
    "name": "test",
    "value": 123,
    "timestamp": "2024-02-07T10:30:00"
  }
}
[VERBOSE] Operation completed in 0.23s
Project Demo
Video
[Add your demo video link here - YouTube, Google Drive, etc.]

Explain what the video demonstrates - key features, user flow, technical highlights

Additional Demos
[Add any extra demo materials/links - Live site, APK download, online demo, etc.]

AI Tools Used (Optional - For Transparency Bonus)
If you used AI tools during development, document them here for transparency:

Tool Used: [e.g., GitHub Copilot, v0.dev, Cursor, ChatGPT, Claude]

Purpose: [What you used it for]

Example: "Generated boilerplate React components"
Example: "Debugging assistance for async functions"
Example: "Code review and optimization suggestions"
Key Prompts Used:

"Create a REST API endpoint for user authentication"
"Debug this async function that's causing race conditions"
"Optimize this database query for better performance"
Percentage of AI-generated code: [Approximately X%]

Human Contributions:

Architecture design and planning
Custom business logic implementation
Integration and testing
UI/UX design decisions
Note: Proper documentation of AI usage demonstrates transparency and earns bonus points in evaluation!

Team Contributions
[Name 1]: [Specific contributions - e.g., Frontend development, API integration, etc.]
[Name 2]: [Specific contributions - e.g., Backend development, Database design, etc.]
[Name 3]: [Specific contributions - e.g., UI/UX design, Testing, Documentation, etc.]
License
This project is licensed under the [LICENSE_NAME] License - see the LICENSE file for details.

Common License Options:

MIT License (Permissive, widely used)
Apache 2.0 (Permissive with patent grant)
GPL v3 (Copyleft, requires derivative works to be open source)
Made with ❤️ at TinkerHub
