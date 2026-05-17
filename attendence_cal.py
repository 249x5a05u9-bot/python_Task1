# Smart Attendance Calculator

# Get input from user
total_classes = int(input("Enter total number of classes held: "))
attended_classes = int(input("Enter number of classes attended: "))

# Calculate attendance percentage
attendance_percentage = (attended_classes / total_classes) * 100

# Display attendance
print("\nAttendance Percentage =", round(attendance_percentage, 2), "%")

# Check attendance status
if attendance_percentage < 75:
    print("Warning: Your attendance is below 75% ⚠️")
    print("You need to attend more classes.")
else:
    print("Good! Your attendance is above 75% ✅")



    '''
    
    output:-
    
    Enter total number of classes held: 80
    Enter number of classes attended: 71

    Attendance Percentage = 88.75 %
    Good! Your attendance is above 75% ✅

    Enter total number of classes held: 100
    Enter number of classes attended: 45

    Attendance Percentage = 45.0 %
    Warning: Your attendance is below 75% ⚠️
    You need to attend more classes.
    
    '''