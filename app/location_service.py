from app.db import get_connection

def get_locations(loc_from: str, loc_to: str):

    conn = get_connection()
    cursor = conn.cursor()

    sql = """
        SELECT stoloc
        FROM locmst
        WHERE wh_id = :wh_id
          AND arecod IN ('RACK01','CF01','CF02')
          AND stoloc BETWEEN :loc_from AND :loc_to
        ORDER BY stoloc
    """

    cursor.execute(sql, {
        "wh_id": "ASH01",
        "loc_from": loc_from,
        "loc_to": loc_to
    })

    rows = cursor.fetchall()

    cursor.close()
    conn.close()

    return [r[0] for r in rows]