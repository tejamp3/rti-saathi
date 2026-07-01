from app.rti_agent import draft_rti

result = draft_rti(
    user_problem="My local municipal corporation has not cleared garbage for 3 weeks despite multiple complaints.",
    state="Telangana"
)
print(result)