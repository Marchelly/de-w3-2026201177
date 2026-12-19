
from sqlalchemy import text
from database import engine


def vulnerable_query(branch_name):
    query = f"""
        SELECT person_id, name, branch
        FROM dim_person
        WHERE branch = '{branch_name}'
    """

    with engine.connect() as connection:
        result = connection.execute(text(query))
        return result.fetchall()


def safe_query(branch_name):
    query = text("""
        SELECT person_id, name, branch
        FROM dim_person
        WHERE branch = :branch_name
    """)

    with engine.connect() as connection:
        result = connection.execute(
            query,
            {"branch_name": branch_name}
        )
        return result.fetchall()


if __name__ == "__main__":
    normal_input = "Nərimanov"
    attack_input = "Nərimanov' OR '1'='1"

    print("VULNERABLE QUERY:")
    print("Normal result count:", len(vulnerable_query(normal_input)))
    print("Attack result count:", len(vulnerable_query(attack_input)))

    print("\nSAFE PARAMETERIZED QUERY:")
    print("Normal result count:", len(safe_query(normal_input)))
    print("Attack result count:", len(safe_query(attack_input)))
