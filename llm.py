def analyze_code_quality(code: str):
    improvements = []
    corrections = []
    score = 10

    # Readability
    if "mp" in code:
        improvements.append(
            "Use a descriptive variable name instead of 'mp' (e.g., value_to_index)."
        )
        score -= 1

    # Edge case handling
    if "if not nums" not in code:
        improvements.append(
            "Handle edge cases explicitly (e.g., empty list or list with fewer than 2 elements)."
        )
        score -= 1

    # Return safety
    if "return None" not in code:
        improvements.append(
            "Add an explicit return when no valid answer exists."
        )
        score -= 1

    if not improvements:
        improvements.append("Code is clean, readable, and interview-ready.")

    return score, improvements, corrections


def explain_code_mock(code: str):
    code_lower = code.lower()

    # ---------------- HASH MAP DETECTION ----------------
    if (
        "dict" in code_lower
        or "{}" in code_lower
        or "in mp" in code_lower
        or "map" in code_lower
    ):
        pattern = "Hash Map (Optimized Approach)"

        concept = """
This solution uses a **Hash Map** to store previously visited values.
For each element, it checks whether the required complement already exists
in constant time, avoiding nested loops.
"""

        complexity = """
**Time Complexity:** O(n)  
**Space Complexity:** O(n)
"""

        edge_cases = [
            "Empty input list",
            "List with only one element",
            "No valid pair exists",
            "Duplicate values"
        ]

        steps = [
            "Initialize an empty hash map",
            "Iterate through the array",
            "Compute the complement (target − current value)",
            "Check if the complement exists in the hash map",
            "If found, return indices",
            "Otherwise, store the current value in the map"
        ]

        dry_run = [
            {
                "Iteration": 1,
                "Index": 0,
                "Current Value": 2,
                "Hash Map": "{}",
                "What happens": "2 is stored in the hash map"
            },
            {
                "Iteration": 2,
                "Index": 1,
                "Current Value": 7,
                "Hash Map": "{2: 0}",
                "What happens": "Complement found → solution returned"
            }
        ]

        interview_tips = [
            "Always explain the brute-force approach first (O(n²))",
            "Explain how hash map lookup reduces time to O(1)",
            "Mention space–time tradeoff clearly",
            "Explain why early return improves performance"
        ]

    # ---------------- TWO POINTER ----------------
    elif "left" in code_lower and "right" in code_lower:
        pattern = "Two Pointer Technique"

        concept = """
The Two Pointer technique uses two indices moving towards each other.
It is efficient for **sorted arrays** and avoids extra space usage.
"""

        complexity = """
**Time Complexity:** O(n)  
**Space Complexity:** O(1)
"""

        edge_cases = [
            "Input array must be sorted",
            "No valid pair exists",
            "Very small input size"
        ]

        steps = [
            "Initialize left pointer at the start",
            "Initialize right pointer at the end",
            "Check the sum of both pointers",
            "Move pointers based on comparison",
            "Stop when pointers cross or solution is found"
        ]

        dry_run = [
            {
                "Iteration": 1,
                "Left": 0,
                "Right": 4,
                "Sum": 6,
                "What happens": "Sum < target → move left pointer"
            },
            {
                "Iteration": 2,
                "Left": 1,
                "Right": 4,
                "Sum": 9,
                "What happens": "Target found"
            }
        ]

        interview_tips = [
            "Mention sorted array requirement",
            "Explain why space complexity is O(1)",
            "Explain pointer movement logic clearly"
        ]

    # ---------------- GENERIC / BRUTE ----------------
    else:
        pattern = "Iterative / Brute Force Approach"

        concept = """
This solution processes elements sequentially using loops.
It is simple but may not scale well for large inputs.
"""

        complexity = """
**Time Complexity:** O(n) or O(n²) depending on nesting  
**Space Complexity:** O(1)
"""

        edge_cases = [
            "Empty input",
            "Large input size causing performance issues"
        ]

        steps = [
            "Start loop",
            "Process each element",
            "Apply condition",
            "Return result"
        ]

        dry_run = [
            {
                "Iteration": 1,
                "Index": 0,
                "What happens": "Element processed"
            }
        ]

        interview_tips = [
            "Explain this as a baseline approach",
            "Discuss how it can be optimized"
        ]

    score, improvements, corrections = analyze_code_quality(code)

    return (
        pattern,
        concept,
        complexity,
        edge_cases,
        steps,
        dry_run,
        interview_tips,
        score,
        improvements,
        corrections
    )
