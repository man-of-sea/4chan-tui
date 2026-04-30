from textual.app import App, ComposeResult
from textual.widgets import Header, Footer, ListView, ListItem, Label
from textual.screen import Screen
import api
import models

class BoardListScreen(Screen):
    def compose(self) -> ComposeResult:
        yield Header()
        yield ListView(id="board-list")
        yield Footer()

    def on_mount(self) -> None:
        boards = api.get_boards()
        list_view = self.query_one("#board-list", ListView)
        for board in boards:
            label = f"/{board['board']}/ - {board['title']}"
            list_view.append(ListItem(Label(label)))

    def on_list_view_selected(self, event: ListView.Selected) -> None:
        index = event.list_view.index
        boards = api.get_boards()
        selected = boards[index]
        self.app.push_screen(ThreadListScreen(selected["board"]))

class ThreadListScreen(Screen):
    def __init__(self, board: str) -> None:
        super().__init__()
        self.board = board

    def compose(self) -> ComposeResult:
        yield Header()
        yield ListView(id="thread-list")
        yield Footer()

    def on_mount(self) -> None:
        catalog = api.get_catalogue(self.board)
        list_view = self.query_one("#thread-list", ListView)
        self.threads = []
        for page in catalog:
            for thread in page["threads"]:
                self.threads.append(thread)
                preview = models.format_thread_preview(thread)
                list_view.append(ListItem(Label(preview)))

    def on_list_view_selected(self, event: ListView.Selected) -> None:
        index = event.list_view.index
        thread = self.threads[index]
        self.app.push_screen(ThreadScreen(self.board, thread["no"]))

    def on_key(self, event) -> None:
        if event.key == "escape":
            self.app.pop_screen()

class ThreadScreen(Screen):
    def __init__(self, board: str, thread_no: int) -> None:
        super().__init__()
        self.board = board
        self.thread_no = thread_no
    
    def compose(self) -> ComposeResult:
        yield Header()
        yield ListView(id="post-list")
        yield Footer()

    def on_mount(self) -> None:
        posts = api.get_thread(self.board, self.thread_no)
        list_view = self.query_one("#post-list", ListView)
        for post in posts:
            text = models.format_post(post)
            list_view.append(ListItem(Label(text)))

    def on_key(self, event) -> None:
        if event.key == "escape":
            self.app.pop_screen()

class ChanApp(App):
    def on_mount(self) -> None:
        self.push_screen(BoardListScreen())

if __name__ == "__main__":
    app = ChanApp()
    app.run()