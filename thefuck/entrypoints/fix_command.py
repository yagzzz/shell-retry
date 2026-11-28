from pprint import pformat
import os
import sys
from difflib import SequenceMatcher
from itertools import islice
from .. import logs, types, const
from ..conf import settings
from ..corrector import get_corrected_commands
from ..exceptions import EmptyCommand
from ..ui import select_command
from ..utils import format_raw_script, get_alias, get_all_executables
from ..shells import shell


def _get_raw_command(known_args):
    if known_args.force_command:
        return [known_args.force_command]
    elif not os.environ.get('TF_HISTORY'):
        return known_args.command
    else:
        history = os.environ['TF_HISTORY'].split('\n')[::-1]
        alias = get_alias()
        executables = get_all_executables()
        for command in history:
            diff = SequenceMatcher(a=alias, b=command).ratio()
            if diff < const.DIFF_WITH_ALIAS or command in executables:
                return [command]
    return []


def fix_command(known_args):
    """Fixes previous command. Used when `thefuck` called without arguments."""
    settings.init(known_args)
    with logs.debug_time('Total'):
        logs.debug(u'Run with settings: {}'.format(pformat(settings)))
        raw_command = _get_raw_command(known_args)

        try:
            command = types.Command.from_raw_script(raw_command)
        except EmptyCommand:
            logs.debug('Empty command, nothing to do')
            return

        corrected_commands = get_corrected_commands(command)
        selected_command = select_command(corrected_commands)

        if selected_command:
            selected_command.run(command)
        else:
            sys.exit(1)


def preview_command(known_args):
    """Use captured output without running or replaying the input command."""
    script = format_raw_script(known_args.command)
    if not script:
        print('A command is required for preview.', file=sys.stderr)
        return 2
    try:
        with known_args.preview.open(encoding='utf-8', errors='replace') as output_file:
            output = output_file.read(256 * 1024 + 1)
    except OSError as error:
        print('Could not read command output: {}'.format(error), file=sys.stderr)
        return 2
    if len(output) > 256 * 1024:
        print('Command output exceeds the preview limit.', file=sys.stderr)
        return 2

    settings.init(known_args)
    command = types.Command(shell.from_shell(script), output)
    corrections = list(islice(get_corrected_commands(command), 5))
    for correction in corrections:
        print(correction.script)
    return 0 if corrections else 1
