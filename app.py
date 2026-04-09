SUPABASE_URL="https://gnadapbbupvlyexnobxx.supabase.co"
SUPABASE_KEY="eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJpc3MiOiJzdXBhYmFzZSIsInJlZiI6ImduYWRhcGJidXB2bHlleG5vYnh4Iiwicm9sZSI6ImFub24iLCJpYXQiOjE3NzU2MzM1MTgsImV4cCI6MjA5MTIwOTUxOH0.oceqQ6LexFTxYy0o9o_qKs5WRn6vZXjzDJ7SK0UXcX0"

from supabase import create_client
import streamlit as st
db= create_client('https://gnadapbbupvlyexnobxx.supabase.co', 'eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJpc3MiOiJzdXBhYmFzZSIsInJlZiI6ImduYWRhcGJidXB2bHlleG5vYnh4Iiwicm9sZSI6ImFub24iLCJpYXQiOjE3NzU2MzM1MTgsImV4cCI6MjA5MTIwOTUxOH0.oceqQ6LexFTxYy0o9o_qKs5WRn6vZXjzDJ7SK0UXcX0')

st.title('P1- Student_record')
students=[
    {"name":"Ali Hassen", "email":"ali@uni.edu","age":20, "gpa":3.8},
    {"name":"Siti aishah", "email":"siti@uni.edu","age":21,"gpa":3.2},
    {"name":"Raj kumar", "email":"raj@uni.edu","age":19,"gpa":2.9},
    {"name":"Lin wei", "email":"lin@uni.edu","age":22,"gpa":3.5},
]
db.table('students').insert(students).execute()
ids={r['name']:r['id'] for r in db.table('students').select('id,name').execute().data}

enrollments=[
    {"student_id":ids["Ali Hassen"], "course":"RDBMS", "grade":"A"},
     {"student_id":ids["Ali Hassen"], "course":"Networks", "grade":"B"},
      {"student_id":ids["Siti aishah"], "course":"RDBMS", "grade":"B"},
       {"student_id":ids["Raj kumar"], "course":"RDBMS", "grade":"C"},
        {"student_id":ids["Lin wei"], "course":"Networks", "grade":"A"},
]
db.table('enrollments').insert(enrollments).execute()

st.subheader('All students')
st.dataframe(db.table('students').select('*').execute().data)

st.subheader('gpa>=3.5')
st.dataframe(db.table('students').select('name,gpa').gte('gpa',3.5).execute().data)

st.subheader('RDBMS enrollments(JOIN)')
st.dataframe(db.table('enrollments').select('grade,students(name)').eq('course','RDBMS').execute().data)

db.table('students').update({'gpa':3.9}).eq('name','Ali Hassen').execute()
st.write('Ali updated:',db.table('students').select('name,gpa').eq('name','Ali Hassen').execute().data)