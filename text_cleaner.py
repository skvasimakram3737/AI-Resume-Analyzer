
import re


def clean_resume_text(text):
    """
    Clean extracted resume text while preserving
    technical terms such as C++, C#, and .NET.
    """

    if not isinstance(text, str):
        raise TypeError("Input must be a string.")

    # Convert text to lowercase
    text = text.lower()

    # Normalize common technical terms before cleaning
    text = text.replace("c++", "cplusplus")
    text = text.replace("c#", "csharp")
    text = text.replace(".net", "dotnet")

    # Remove unwanted characters
    text = re.sub(r"[^a-z0-9\s]", " ", text)

    # Restore normalized technical terms
    text = text.replace("cplusplus", "c++")
    text = text.replace("csharp", "c#")
    text = text.replace("dotnet", ".net")

    # Remove extra whitespace
    text = re.sub(r"\s+", " ", text)

    return text.strip()
