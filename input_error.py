def input_error(func):
    def inner(*args, **kwargs):
        try:
            return func(*args, **kwargs)
        except ValueError:
            return "Wrong number of arguments provided. Check Help menu."
        except KeyError as ke:
            return f"Key error: {ke}"
        except IndexError:
            return "Index error: List index out of range."

    return inner