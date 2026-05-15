from app.models.league import League


def get_leagues():
    return [
        League(
            id=1,
            name="Example Dallas League",
            location="Example Pickleball Club",
            description="Placeholder league data until scraping is added.",
            average_dupr_enrolled=3.5,
        )
    ]