from FinalProject import project

def test_init():
    user=project.User("CS50")
    assert user.lives==3
    assert user.score==0

def test_display_status():
    user2=project.User("CS50X")
    user2.score=210
    assert project.display_status(user2,3)=="Round 3 - Player: CS50X | Score: 210 | Lives: 3"

def test_display_user_level():
    user3=project.User("CS50P")
    user3.score=70
    assert project.display_user_level(user3)=="Player Level: Intermediate"
    user3.score=200
    assert project.display_user_level(user3)=="Player Level: Expert"
    user3.score=20
    assert project.display_user_level(user3)=="Player Level: Beginner"

