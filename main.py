from pyscript import document

def compute_average(event):
    # Get the input values
    score1_input = document.getElementById("score1").value
    score2_input = document.getElementById("score2").value

    # Check for empty input first
    if score1_input == "" or score2_input == "":
        result = "Please enter both scores."
    
    # Check if both scores are valid numbers (allowing negative numbers and decimals)
    elif not (score1_input.replace('-', '', 1).replace('.', '', 1).isdigit()) \
         or not (score2_input.replace('-', '', 1).replace('.', '', 1).isdigit()):
        result = "Please enter valid numbers for both scores."
    
    else:
        # Convert strings to floats before doing any comparisons
        score1_input = float(score1_input)
        score2_input = float(score2_input)
    
        # Check if scores are within the range 0 to 30
        if score1_input < 0 or score1_input > 30 or score2_input < 0 or score2_input > 30:
            result = "Scores must be between 0 and 30."
        
        else:
            # Compute average if all previous checks pass
            average = (score1_input + score2_input) / 2

            # Determine the result based on the average
            if average >= 15:
                result = "Yes, keep it up! >ᴗ<"  # Passing average message
            else:
                result = "Nope, but you can do better •ᴗ•"  # Failing average message

            # Check for perfect scores (both scores are 30)
            if score1_input == 30 and score2_input == 30:
                result = "Wow, perfect! You're doing great! ˶ˆᗜˆ˵ "

            # Check if both scores are zero
            elif score1_input == 0 and score2_input == 0:
                result = "No! Both scores are zero! Try harder next time ᗒᗣᗕ "

            # Display average result
            document.getElementById("average").innerText = str(round(average, 2))

    # Display the final result message
    document.getElementById("result").innerText = result

