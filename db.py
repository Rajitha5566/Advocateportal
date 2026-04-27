import mysql.connector
import streamlit as st


def get_connection():
    return mysql.connector.connect(
        host=st.secrets["mysql"]["host"],
        port=int(st.secrets["mysql"]["port"]),
        user=st.secrets["mysql"]["user"],
        password=st.secrets["mysql"]["password"],
        database=st.secrets["mysql"]["database"]
    )


def save_appointment(name, phone, email, matter_type, preferred_date, message):
    conn = get_connection()
    cursor = conn.cursor()

    query = """
    INSERT INTO appointments
    (name, phone, email, matter_type, preferred_date, message)
    VALUES (%s, %s, %s, %s, %s, %s)
    """

    values = (name, phone, email, matter_type, preferred_date, message)

    cursor.execute(query, values)
    conn.commit()

    cursor.close()
    conn.close()


def save_enquiry(name, phone, email, subject, message):
    conn = get_connection()
    cursor = conn.cursor()

    query = """
    INSERT INTO enquiries
    (name, phone, email, subject, message)
    VALUES (%s, %s, %s, %s, %s)
    """

    values = (name, phone, email, subject, message)

    cursor.execute(query, values)
    conn.commit()

    cursor.close()
    conn.close()


def get_appointments():
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)

    query = """
    SELECT id, name, phone, email, matter_type, preferred_date, message, created_at
    FROM appointments
    ORDER BY created_at DESC
    """

    cursor.execute(query)
    data = cursor.fetchall()

    cursor.close()
    conn.close()

    return data


def get_enquiries():
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)

    query = """
    SELECT id, name, phone, email, subject, message, created_at
    FROM enquiries
    ORDER BY created_at DESC
    """

    cursor.execute(query)
    data = cursor.fetchall()

    cursor.close()
    conn.close()

    return data