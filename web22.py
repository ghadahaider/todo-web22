import streamlit as st
import functions

todos=functions.get_todos()

def add_todo():
    todo=st.session_state['new_todo'] + '\n'
    todos.append(todo)
    print(todos)
    functions.write_todos(todos)

st.title('MY First App')
st.subheader('HERE YOU CAN MANGE YOUR LIFE')
st.write("let's get started")

for index,todo in enumerate(todos):
    check=st.checkbox(todo,key= todo)
    if check:
        todos.pop(index)
        functions.write_todos(todos)
        del st.session_state[todo]
        st.rerun()

st.text_input(label='',placeholder='Enter aTodo..',on_change =add_todo
              ,key='new_todo')
print('Hello')
print ('Hiiiiiiiiii')
#st.session_state