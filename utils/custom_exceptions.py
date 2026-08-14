import sys

class CustomException(Exception):
    def __init__(self, message:str, error_detail:Exception=None):
        self.error_message=self.get_detailed_error_message(message, error_detail)
        super().__init__(self.error_message)

    @staticmethod
    def get_detailed_error_message(message, error_detail):
        __, __, exc_tb = sys.exc_info()
        # Sécurité si l'exception est levée sans traceback actif
        if exc_tb is not None:
            file_name = exc_tb.tb_frame.f_code.co_filename
            line_number = exc_tb.tb_lineno
        else:
            file_name = "Inconnu"
            line_number = "Inconnu"
            
        return (
            f"{message} |"
            f"Error : {error_detail} |" 
            f"File Name: {file_name} |"
            f"Line Number: {line_number} |"
            )

    def __str__(self):
        return self.error_message

    

