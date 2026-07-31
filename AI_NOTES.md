# AI Notes

## 1. Which parts of the code were AI-generated vs. written by you
Most of the work, including the structural foundation, logic, and tests, was written and implemented by me. I used an AI coding assistant primarily to verify and recheck my implementation. I also used it to quickly scaffold the boilerplate for the FastAPI app and the Pydantic models, but the core routing logic, in-memory data handling, and test validation were driven by me.

## 2. What you validated, tested, or changed in the AI's output, and why
- **File persistence:** The AI initially suggested a pure in-memory dictionary. I changed it to back up with a local JSON file (`database.py`) because otherwise, data would be lost every time the uvicorn server restarts.
- **Test isolation:** I noticed the AI's suggestions would use the same `data.json` file for running tests, which would pollute local data. I modified the `conftest.py` fixture to explicitly override the file path to use a `test_data.json` file and clear it before and after tests.
- **Date serialization:** I validated the `database.py` serialization logic. The AI initially passed the Pydantic model directly to `json.dump`, which would fail because `datetime.date` objects are not JSON serializable by default. I changed the `add` method to explicitly convert the date to a string before appending it to the JSON file.
- **Testing:** I manually wrote the assertions in the pytest suite to ensure the edge cases (like deleting a non-existent expense) were properly covered.

## 3. Any AI suggestion you decided not to use, and why
The AI suggested adding Docker support and search functionality to hit multiple bonus points. I decided against including Docker because it adds unnecessary overhead to the setup process for a simple 4-hour assignment, and might cause issues if the reviewer does not have Docker running locally. The instructions requested "exact commands to install dependencies, start the server, and run the tests", which is most reliably done natively with `pip` and `uvicorn`. I also stuck to just the OpenAPI docs and monthly summary as bonuses to keep the codebase clean and focused on the core requirements.
