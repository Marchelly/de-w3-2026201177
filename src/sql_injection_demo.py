from sqlalchemy import text
from database import engine


def vulnerable_query(person_id):
    query = f"""
        SELECT person_id, name
        FROM dim_person
        WHERE person_id = {person_id}
    """

    with engine.connect() as connection:
        result = connection.execute(text(query))
        return result.fetchall()


def safe_query(person_id):
    query = text("""
        SELECT person_id, name
        FROM dim_person
        WHERE person_id = :person_id
    """)

    with engine.connect() as connection:
        result = connection.execute(
            query,
            {"person_id": person_id}
        )
        return result.fetchall()


if __name__ == "__main__":
    normal_id = 100
    attack_input = "100 OR 1=1"

    print("VULNERABLE QUERY:")
    print("Normal result count:", len(vulnerable_query(normal_id)))
    print("Attack result count:", len(vulnerable_query(attack_input)))

    print("\nSAFE PARAMETERIZED QUERY:")
    print("Normal result count:", len(safe_query(normal_id)))

    try:
        print("Attack result:", safe_query(attack_input))
    except Exception as error:
        print("Attack rejected:", error)