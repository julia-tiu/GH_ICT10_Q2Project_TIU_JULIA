from pyscript import document

def show_section(section_id):
    sections = document.querySelectorAll('section')
    for section in sections:
        section.classList.remove('active')
    
    selected = document.getElementById(section_id)
    selected.classList.add('active')