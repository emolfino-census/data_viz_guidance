"""Compatibility import for the Interactive Chart view scripts.

The shared code is split into themed modules. View scripts can keep
`import interactive_helpers as h`.
"""
from acs_stats import *  # noqa: F403
from interactive_styles import *  # noqa: F403
from interactive_data import *  # noqa: F403
from interactive_charts import *  # noqa: F403
from interactive_pages import *  # noqa: F403
