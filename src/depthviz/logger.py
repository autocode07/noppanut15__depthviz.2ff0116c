"""
This module contains the progress bar logger class for the DepthViz application.
"""

from proglog import TqdmProgressBarLogger


class DepthVizProgessBarLogger(TqdmProgressBarLogger):  # type: ignore
    """
    Class to handle the progress bar logger for the DepthViz application,
    inheriting from TqdmProgressBarLogger.
    """

    def __init__(
        self, description: str, unit: str, color: str, ncols: int = 70
    ) -> None:
        super().__init__(
            init_state=None,
            bars=None,
            leave_bars=False,
            ignored_bars=None,
            logged_bars="all",
            notebook="default",
            print_messages=False,
            min_time_interval=0,
            ignore_bars_under=0,
        )
        self.__description = description
        self.__unit = unit
        self.__color = color
        self.__ncols = ncols

    def new_tqdm_bar(self, bar: str) -> None:
        """Create a new tqdm bar, possibly replacing an existing one."""
        from tqdm import tqdm
    
        self.bars[bar] = tqdm(
            desc=self.__description,
            unit=self.__unit,
            color=self.__color,
            ncols=self.__ncols,
            leave=False,
        )
