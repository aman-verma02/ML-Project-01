# you’re basically defining a custom error handling system for your project instead of relying only on default Python errors.


'''
🤔 Why we use it
✅ 1. Better debugging
You instantly know:
Which file caused the error
Which line number
What went wrong


✅ 2. Cleaner error handling across project
Instead of writing messy try/except everywhere, you standardize it:


✅ 3. Professional project structure
In real-world ML systems:
Errors need to be logged properly
Debugging needs to be fast
Code should be consistent
This pattern helps achieve that.


✅ 4. Works well with logging
Usually paired with a logger.py file, so errors are both:
printed
saved to log files




[ Your Code Runs ]
        |
        v
[ Something goes wrong ❌ ]
(e.g., 1 / 0)
        |
        v
[ Python raises default error ]
ZeroDivisionError
        |
        v
[ try-except block catches it ]
except Exception as e
        |
        v
[ You pass error to CustomException ]
CustomException(e, sys)
        |
        v
[ sys.exc_info() extracts details ]
- file name 📄
- line number 🔢
        |
        v
[ CustomException formats message ]
"Error in file X at line Y: reason"
        |
        v
[ Final output shown to you ✅ ]

'''






import sys
from src.logger import logging

def error_message_detail(error, error_detail: sys):
    _, _, exc_tb = error_detail.exc_info()
    file_name = exc_tb.tb_frame.f_code.co_filename
    error_message = "Error occured in python script name [{0}] line number [{1}] error message [{2}]".format(
        file_name, exc_tb.tb_lineno, str(error)
    )
    return error_message

class CustomException(Exception):
    def __init__(self, error_message, error_detail: sys):
        super().__init__(error_message)
        self.error_message = error_message_detail(error_message, error_detail= error_detail)

    def __str__(self):
        return self.error_message
    

