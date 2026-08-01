def student_report(name,score):
    """
    name(str):
    score(list):
    tuple:
    """
    if not score:
        return name, 0, "Գնահատականներ չկան"
    average_score = sum(score) / len(score)

    if average_score >= 60:
        status = "Անցել է"
    else:
        status = "Չի անցել"

    return  name, average_score, status        
student,avg,status = student_report("Արմեն", [70, 86, 91, 54])
print(f"ՈՒսանող: {student} | Միջին միավոր։ {avg} | Կարգավիճակ: {status}") 
