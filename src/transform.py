
import pandas as pd
from sqlalchemy import text

from database import engine


def load_dimensions():
    """Dimension cədvəllərini yaradır və doldurur."""

    with engine.begin() as conn:

        # Əvvəlki nəticələri təmizlə
        conn.execute(text("DELETE FROM fact_events"))
        conn.execute(text("DELETE FROM dim_person"))
        conn.execute(text("DELETE FROM dim_item"))
        conn.execute(text("DELETE FROM dim_date"))
        conn.execute(text("DELETE FROM dim_branch"))

        # CSV məlumatlarını oxu
        people_df = pd.read_sql(
            "SELECT * FROM raw_people", conn
        )

        items_df = pd.read_sql(
            "SELECT * FROM raw_items", conn
        )

        events_df = pd.read_sql(
            "SELECT * FROM raw_events", conn
        )

        changes_df = pd.read_sql(
            "SELECT * FROM raw_changes", conn
        )

        # 1. DIM_BRANCH
        branches = pd.concat([
            people_df["branch"],
            events_df["branch"]
        ]).dropna().unique()

        branch_df = pd.DataFrame({
            "branch_key": range(1, len(branches) + 1),
            "branch_name": sorted(branches)
        })

        branch_df.to_sql(
            "dim_branch",
            con=conn,
            if_exists="append",
            index=False
        )

        # 2. DIM_ITEM
        item_df = items_df[
            ["item_id", "title", "category", "price"]
        ].copy()

        item_df.insert(
            0, "item_key", range(1, len(item_df) + 1)
        )

        item_df.to_sql(
            "dim_item",
            con=conn,
            if_exists="append",
            index=False
        )

        # 3. DIM_DATE
        events_df["event_date"] = pd.to_datetime(
            events_df["event_date"]
        )

        start_date = events_df["event_date"].min()
        end_date = events_df["event_date"].max()

        dates = pd.date_range(
            start=start_date,
            end=end_date,
            freq="D"
        )

        date_df = pd.DataFrame({
            "full_date": dates
        })

        date_df["date_key"] = (
            date_df["full_date"].dt.strftime("%Y%m%d").astype(int)
        )

        date_df["year"] = date_df["full_date"].dt.year
        date_df["quarter"] = date_df["full_date"].dt.quarter
        date_df["month"] = date_df["full_date"].dt.month
        date_df["month_name"] = date_df["full_date"].dt.month_name()
        date_df["day_of_week"] = (
            date_df["full_date"].dt.dayofweek + 1
        )
        date_df["is_weekend"] = (
            date_df["full_date"].dt.dayofweek >= 5
        )

        date_df["full_date"] = date_df["full_date"].dt.date

        date_df = date_df[
            [
                "date_key",
                "full_date",
                "year",
                "quarter",
                "month",
                "month_name",
                "day_of_week",
                "is_weekend"
            ]
        ]

        date_df.to_sql(
            "dim_date",
            con=conn,
            if_exists="append",
            index=False
        )

        # 4. DIM_PERSON - SCD TYPE 2
        changes_df["changed_at"] = pd.to_datetime(
            changes_df["changed_at"]
        )

        people_records = []

        for _, person in people_df.iterrows():

            person_id = person["person_id"]

            person_changes = changes_df[
                changes_df["person_id"] == person_id
            ].sort_values("changed_at")

            current_branch = person["branch"]
            current_plan = person["plan"]

            if len(person_changes) == 0:
                people_records.append({
                    "person_id": person_id,
                    "name": person["name"],
                    "branch": current_branch,
                    "plan": current_plan,
                    "valid_from": pd.Timestamp("1900-01-01").date(),
                    "valid_to": pd.Timestamp("9999-12-31").date(),
                    "is_current": True
                })

            else:
                first_change = person_changes.iloc[0]

                people_records.append({
                    "person_id": person_id,
                    "name": person["name"],
                    "branch": current_branch,
                    "plan": current_plan,
                    "valid_from": pd.Timestamp("1900-01-01").date(),
                    "valid_to": (
                        first_change["changed_at"]
                        - pd.Timedelta(days=1)
                    ).date(),
                    "is_current": False
                })

                for index, (_, change) in enumerate(
                    person_changes.iterrows()
                ):

                    if pd.notna(change["new_branch"]):
                        current_branch = change["new_branch"]

                    if pd.notna(change["new_plan"]):
                        current_plan = change["new_plan"]

                    valid_from = change["changed_at"]

                    if index + 1 < len(person_changes):
                        next_change = person_changes.iloc[index + 1]
                        valid_to = (
                            next_change["changed_at"]
                            - pd.Timedelta(days=1)
                        ).date()
                        is_current = False
                    else:
                        valid_to = pd.Timestamp(
                            "9999-12-31"
                        ).date()
                        is_current = True

                    people_records.append({
                        "person_id": person_id,
                        "name": person["name"],
                        "branch": current_branch,
                        "plan": current_plan,
                        "valid_from": valid_from.date(),
                        "valid_to": valid_to,
                        "is_current": is_current
                    })

        person_df = pd.DataFrame(people_records)

        person_df.insert(
            0,
            "person_key",
            range(1, len(person_df) + 1)
        )

        person_df.to_sql(
            "dim_person",
            con=conn,
            if_exists="append",
            index=False
        )

    print("All dimensions and SCD Type 2 history loaded!")
    print("Date records:", len(date_df))
    print("Branch records:", len(branch_df))
    print("Item records:", len(item_df))
    print("Person versions:", len(people_records))


def load_fact_events():
    """Fact cədvəlini dimension cədvəlləri ilə əlaqələndirir."""

    with engine.begin() as conn:

        conn.execute(text("""
            INSERT INTO fact_events (
                event_id,
                date_key,
                person_key,
                item_key,
                branch_key,
                quantity,
                unit_price,
                revenue
            )
            SELECT
                e.event_id,

                CAST(
                    strftime(
                        '%Y%m%d',
                        CAST(e.event_date AS DATE)
                    ) AS INTEGER
                ),

                p.person_key,
                i.item_key,
                b.branch_key,
                e.quantity,
                i.price,
                e.quantity * i.price

            FROM raw_events e

            JOIN dim_person p
                ON e.person_id = p.person_id
                AND CAST(e.event_date AS DATE)
                    BETWEEN p.valid_from AND p.valid_to

            JOIN dim_item i
                ON e.item_id = i.item_id

            JOIN dim_branch b
                ON e.branch = b.branch_name

            JOIN dim_date d
                ON d.date_key = CAST(
                    strftime(
                        '%Y%m%d',
                        CAST(e.event_date AS DATE)
                    ) AS INTEGER
                )
        """))

        fact_count = conn.execute(
            text("SELECT COUNT(*) FROM fact_events")
        ).scalar()

    print("Fact events loaded successfully!")
    print("Fact event records:", fact_count)


if __name__ == "__main__":
    load_dimensions()
    load_fact_events()
