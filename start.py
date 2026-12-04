
#ساخت.شده.توسط.اهورا
#کمپانی.زرتآل
#𝒁𝒆𝒓𝑻𝒂𝒍

import asyncio
import json
import os
import time
import textwrap

from pathlib import Path
from rich.console import Console
from rich.text import Text
from rich.panel import Panel
from rich.align import Align
from rich.progress import Progress, BarColumn, TextColumn
from maxrubika import Shad


console = Console()

SESSION_NAME = "ahura_listener"
PROFILE_FILE = Path("profile.json")
AUTO_VOTE_INDEX = 0

AUTO_REPLIES = {
    "حاضر": {
        "response": "سلام [ F ] ، حاضر",
        "cooldown": 3 * 60 * 60,
    },

    "خسته نباشید": {
        "response": "خسته نباشید!",
        "cooldown": 4 * 60 * 60,
    },
}

PURPLE = "\033[95m"
GREEN = "\033[92m"
YELLOW = "\033[93m"
RED = "\033[91m"
RESET = "\033[0m"

processed_polls = set()
processed_messages = set()
reply_cooldowns = {}
event_lock = asyncio.Lock()


FONT = {
    "S": [
        "█████",
        "█    ",
        "█████",
        "    █",
        "█████",
    ],
    "E": [
        "█████",
        "█    ",
        "████ ",
        "█    ",
        "█████",
    ],
    "L": [
        "█    ",
        "█    ",
        "█    ",
        "█    ",
        "█████",
    ],
    "F": [
        "█████",
        "█    ",
        "████ ",
        "█    ",
        "█    ",
    ],
    "H": [
        "█   █",
        "█   █",
        "█████",
        "█   █",
        "█   █",
    ],
    "A": [
        " ███ ",
        "█   █",
        "█████",
        "█   █",
        "█   █",
    ],
    "D": [
        "████ ",
        "█   █",
        "█   █",
        "█   █",
        "████ ",
    ],
}


def show_logo():

    parts = [
        ("SELF", "bold white"),
        ("S", "bold green"),
        ("ha", "bold yellow"),
        ("d", "bold white"),
    ]

    lines = [Text() for _ in range(5)]

    for word, style in parts:

        for row in range(5):

            for char in word:

                lines[row].append(
                    FONT[char.upper()][row] + "  ",
                    style=style
                )

            lines[row].append("   ")

    console.print()

    for line in lines:
        console.print(
            Align.center(line)
        )

    console.print()

    console.print(
        Align.center(
            Text("SELF SHAD AUTOMATION", style="bold white")
        )
    )

    console.print(
        Align.center(
            Text("Developed by Ahora | ZerTal", style="cyan")
        )
    )

    console.print()

    links = (
        "[bold white]TELEGRAM[/bold white]  https://t.me/Zertal_ir\n"
        "[bold white]RUBIKA[/bold white]    rubika.ir/zertal_ir\n"
        "[bold white]GITHUB[/bold white]   @Ahora-ir"
    )

    console.print(
        Panel(
            Align.center(links),
            title="[bold green]CONTACT[/bold green]",
            border_style="bright_blue",
            padding=(1, 3)
        )
    )

    console.print()


def load_profile():

    if PROFILE_FILE.exists():

        try:
            with PROFILE_FILE.open(
                "r",
                encoding="utf-8"
            ) as file:

                data = json.load(file)

            name = data.get("full_name", "").strip()

            if len(name.split()) >= 2:
                return name

        except Exception:
            pass

    return None


def save_profile(name):

    data = {
        "full_name": name
    }

    with PROFILE_FILE.open(
        "w",
        encoding="utf-8"
    ) as file:

        json.dump(
            data,
            file,
            ensure_ascii=False,
            indent=4
        )


def get_profile_name():

    name = load_profile()

    if name:
        console.print(
            f"[bold green][+][/bold green] Profile loaded: [bold white]{name}[/bold white]"
        )
        return name

    console.print()
    console.print(
        "[bold red]REQUIRED[/bold red]  [bold white]FULL NAME[/bold white]"
    )

    while True:

        name = console.input(
            "[bold cyan]First and last name:[/bold cyan] "
        ).strip()

        if len(name.split()) >= 2:
            break

        console.print(
            "[bold red][!][/bold red] Please enter your first and last name."
        )

    save_profile(name)

    console.print(
        "[bold green][+][/bold green] Profile saved successfully."
    )

    return name


def loading_screen():

    console.print()

    with Progress(
        TextColumn("[bold cyan]Initializing SELF SHAD"),
        BarColumn(bar_width=32),
        TextColumn("[bold green]{task.percentage:>3.0f}%"),
        console=console
    ) as progress:

        task = progress.add_task(
            "Loading",
            total=100
        )

        for _ in range(40):
            time.sleep(0.1)
            progress.update(task, advance=2.5)


def to_dict(value):

    if hasattr(value, "to_dict"):
        return value.to_dict()

    if isinstance(value, dict):
        return value

    return {}


def display_box(title, data, color):

    content = json.dumps(
        data,
        ensure_ascii=False,
        indent=2,
        default=str
    )

    width = 74
    inner_width = width - 4

    print()
    print(color + "╭" + "─" * (width - 2) + "╮" + RESET)

    title_line = f" {title} ".center(
        width - 2,
        "─"
    )

    print(
        color + "│" + title_line + "│" + RESET
    )

    for original_line in content.splitlines():

        wrapped = textwrap.wrap(
            original_line,
            width=inner_width,
            replace_whitespace=False,
            drop_whitespace=False,
            break_long_words=True,
            break_on_hyphens=False
        )

        if not wrapped:
            wrapped = [""]

        for line in wrapped:

            padding = max(
                0,
                inner_width - len(line)
            )

            print(
                color
                + "│ "
                + line
                + " " * padding
                + " │"
                + RESET
            )

    print(
        color + "╰" + "─" * (width - 2) + "╯" + RESET
    )

    print()


async def main():

    os.system("cls" if os.name == "nt" else "clear")

    show_logo()

    bot = Shad(
        session=SESSION_NAME,
        platform="shad_web",
        api_version=6,
        show_welcome=False
    )

    profile_name = None

    @bot.on_new_message()
    async def message_handler(event):

        raw = event.original_data

        if not isinstance(raw, dict):
            return

        if raw.get("action") != "New":
            return

        chat_guid = raw.get("object_guid", "")

        if not chat_guid.startswith("g0"):
            return

        message = raw.get("message", {})

        if not isinstance(message, dict):
            return

        message_id = str(
            message.get("message_id")
            or raw.get("message_id")
            or ""
        )

        message_type = message.get("type")

        if message_type in ("Poll", "Poll2"):

            poll = message.get("poll")

            if not isinstance(poll, dict):
                return

            poll_id = poll.get("poll_id")

            if not poll_id:
                return

            printable = dict(raw)
            printable.pop("client", None)

            display_box(
                "NEW POLL EVENT",
                printable,
                GREEN
            )

            async with event_lock:

                if poll_id in processed_polls:
                    return

                processed_polls.add(poll_id)

                try:

                    status_result = await bot.get_poll_status(
                        poll_id
                    )

                    status_data = to_dict(status_result)

                    poll_status = status_data.get(
                        "poll_status",
                        {}
                    )

                    selection_index = poll_status.get(
                        "selection_index"
                    )

                    if selection_index != -1:

                        print(
                            YELLOW
                            + "[SKIP] Account has already voted."
                            + RESET
                        )

                        return

                    options = poll.get("options", [])

                    if (
                        not options
                        or len(options) <= AUTO_VOTE_INDEX
                    ):

                        print(
                            RED
                            + "[ERROR] First option not found."
                            + RESET
                        )

                        return

                    print(
                        GREEN
                        + "[AUTO VOTE] Voting for the first option..."
                        + RESET
                    )

                    vote_result = await bot.vote_poll(
                        poll_id=poll_id,
                        selection_index=AUTO_VOTE_INDEX
                    )

                    display_box(
                        "AUTO VOTE SUCCESS",
                        to_dict(vote_result),
                        GREEN
                    )

                except Exception as error:

                    print(
                        RED
                        + f"[VOTE ERROR] {type(error).__name__}: {error}"
                        + RESET
                    )

            return

        if message_type == "Text":

            text = message.get("text", "")

            if not isinstance(text, str) or not text:
                return

            if getattr(event, "is_me", False):
                return

            author_guid = message.get(
                "author_object_guid"
            )

            if author_guid == getattr(bot, "guid", None):
                return

            async with event_lock:

                if (
                    message_id
                    and message_id in processed_messages
                ):
                    return

                current_time = time.monotonic()

                for keyword, config in AUTO_REPLIES.items():

                    if keyword not in text:
                        continue

                    cooldown_key = (
                        chat_guid,
                        keyword
                    )

                    last_reply = reply_cooldowns.get(
                        cooldown_key,
                        0
                    )

                    cooldown = config["cooldown"]

                    if current_time - last_reply < cooldown:
                        continue

                    reply = config["response"].replace(
                        "[ F ]",
                        profile_name
                    )

                    printable = dict(raw)
                    printable.pop("client", None)

                    display_box(
                        f"MATCHED KEYWORD: {keyword}",
                        printable,
                        PURPLE
                    )

                    try:

                        await bot.send_message(
                            chat=chat_guid,
                            text=reply,
                            reply_to_message_id=message_id or None
                        )

                        reply_cooldowns[cooldown_key] = (
                            time.monotonic()
                        )

                        if message_id:
                            processed_messages.add(message_id)

                        print(
                            PURPLE
                            + f"[AUTO REPLY] Keyword: {keyword}"
                            + RESET
                        )

                        print(
                            PURPLE
                            + f"[AUTO REPLY] Response: {reply}"
                            + RESET
                        )

                    except Exception as error:

                        print(
                            RED
                            + f"[REPLY ERROR] {type(error).__name__}: {error}"
                            + RESET
                        )

                    break

    try:

        console.print(
            "[bold yellow][*][/bold yellow] Connecting to Shad..."
        )

        await bot.start()

        console.print(
            "[bold green][+][/bold green] Account connected successfully."
        )

        profile_name = get_profile_name()

        loading_screen()

        chats_result = await bot.get_chats(
            all_pages=True
        )

        chats_data = to_dict(chats_result)

        chats = chats_data.get("chats", [])

        group_count = 0

        for chat in chats:

            if isinstance(chat, dict):
                guid = chat.get("object_guid", "")
            else:
                guid = getattr(chat, "object_guid", "")

            if guid and guid.startswith("g0"):
                group_count += 1

        console.print()

        console.print(
            "[bold green][+][/bold green] SELF SHAD activated successfully."
        )

        console.print(
            f"[bold green][+][/bold green] Detected groups: [bold white]{group_count}[/bold white]"
        )

        console.print(
            "[bold yellow][-][/bold yellow] Stop command: [bold white]CTRL + C[/bold white]"
        )

        console.print()

        await bot.run()

    except KeyboardInterrupt:

        console.print(
            "\n[bold yellow][-][/bold yellow] SELF SHAD stopped."
        )

    except Exception as error:

        console.print(
            f"[bold red][ERROR][/bold red] {type(error).__name__}: {error}"
        )

    finally:

        try:
            await bot.close()
        except Exception:
            pass


if __name__ == "__main__":
    asyncio.run(main())
