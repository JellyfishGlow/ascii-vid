"""Provides main entrypoint for the program and input handling.

When the program is run using the main function, input will first be collected
from the user. Then, the video file specified by the user will be compiled to
a text video and saved to the folder specified by the user. During the
compilation process, each frame of the video will be converted to a stream of
ASCII characters, similarly to ASCII art.

Functions:
main: runs the ASCII Video program
"""

import os

class _CompileVideoConfig:
    """Configuration for the compile video operation.
    
    This configuration includes the path of the video file to compile, the
    path of the directory to save the result in, and the width in characters
    of each frame of the result.
    
    Methods:
    get_video_file: return the path of the original video file
    get_save_directory: return the path of the directory to save the result to
    get_width: return the width, in characters, of each resulting frame
    """

    def __init__(self: _CompileVideoConfig, video_file: str,
                 save_directory: str, width: int):
        """Construct a _CompileVideoConfig with the given data.
        
        video_file is the path of the video file to be compiled. This path can
        be absolute or relative to the current working directory.
        
        save_directory is the path of the directory to save the result in.
        This path can be absolute or relative to the current working
        directory.
        
        width is the width, in characters, of each frame of the result.
        """
        self._video_file: str = video_file
        self._save_directory: str = save_directory
        self._width: int = width

    def get_video_file(self: _CompileVideoConfig) -> str:
        """Return the path of the original video file.
        
        This path can be absolute or relative to the current working
        directory.
        """
        return self._video_file

    def get_save_directory(self: _CompileVideoConfig) -> str:
        """Return the path of the directory to save the result to.
        
        This path can be absolute or relative to the current working
        directory.
        """
        return self._save_directory

    def get_width(self: _CompileVideoConfig) -> int:
        """Return the width, in characters, of each resulting frame."""
        return self._width

def prompt_file_path(prompt: str) -> str:
    """Prompt the user for a file path and return the input.
    
    The given prompt will be used to prompt for the file. If the input does
    not refer to an existing file, the user will be given a message telling
    them so and will be prompted again.

    The returned value will be the unmodified input.
    """
    # Get the file path from the user
    path: str = input(prompt)

    # Prompt for a file path until the given path refers to an existing file
    while not os.path.isfile(path):
        print(f"\"{path}\" is not a file. Please double-check your input.")
        path: str = input(prompt)

    return path

def prompt_directory_path(prompt: str) -> str:
    """Prompt the user for a directory path and return the input.
    
    The given prompt will be used to prompt for the directory. If the input
    does not refer to an existing directory, the user will be given a message
    telling them so and will be prompted again.
    
    The returned value will be the unmodified input.
    """
    # Get the directory path from the user
    path: str = input(prompt)

    # Prompt for a directory path until the given path refers to an existing
    # directory
    while not os.path.isdir(path):
        print(f"\"{path}\" is not a directory. Please double-check your"
              f"input.")
        path: str = input(prompt)

    return path

def prompt_int(prompt: str, min: int = None, max: int = None) -> int:
    """Prompt the user for an input and return the result.
    
    The user will be prompted using the given prompt. If the input is not an
    integer, is less than the given minimum, or is greater than the given
    maximum, the user will be given a message describing the issue with their
    input and will be prompted again. This repeats until a valid input is
    received.
    
    If min or max is None, the input will not be checked against a lower bound
    or upper bound, respectively.
    
    The returned value will be the input string converted to an integer.
    """
    # The input
    integer: int = 0
    # Whether the input string is an integer
    isInteger: bool = False

    # Repeatedly prompt the user for an integer so long as
    # (1) the input was not an integer, or
    # (2) there is a lower bound and the input is less than the lower bound, 
    #     or
    # (3) there is an upper bound and the input is greater than the upper
    #     bound.
    while not isInteger \
        or (min is not None and integer < min) \
        or (max is not None and integer > max):

        # Try to convert the input to an integer
        try:
            integer = int(input(prompt))
        except ValueError:
            # An error occurred, so the input is not an integer
            isInteger = False
        else:
            # No error occurred, so the input is an integer
            isInteger = True

        # Tell the user to check that they input an integer
        if not isInteger:
            print("Please ensure that your input is an integer.")
            continue

        # Tell the user to check that their input is at least the min
        if min is not None and integer < min:
            print(f"Your input must be at least {min}.")
            continue

        # Tell the user to check that their input is no greater than the max
        if max is not None and integer > max:
            print(f"Your input must be no greater than {max}.")
            continue

    return integer

def get_user_input() -> _CompileVideoConfig:
    """Prompt the user for each input required for video compilation.
    
    This input includes the path to the file to compile, the path to the
    directory to save the result to, and the width in characters of each frame
    of the result. If any user input is invalid, the user will be prompted
    again until they provide valid input.
    """
    # Get each input from the user
    video_file: str = prompt_file_path("Please enter the path to the video "
                                       "file to compile: ")
    save_dir: str = prompt_directory_path("Please enter the path to the "
                                          "folder you want to save the "
                                          "result in: ")
    width: int = prompt_int("Please enter the desired width, in characters, "
                            "of the result: ",
                            min=1)

    return _CompileVideoConfig(video_file=video_file,
                               save_directory=save_dir,
                               width=width)

def main() -> None:
    """Run the program to take in a video and process it to text.
    
    First, the user will be prompted for input. This includes the original
    video file, the file to save the text video to, and the width, in
    characters, of the result.
    
    The video at the specified location will then be processed frame-by-frame
    into text. These frames will be stored in the specified file in a format
    that can be played back later.
    """
    config: _CompileVideoConfig = get_user_input()

main()