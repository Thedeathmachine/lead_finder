import flet as ft
from core.database import get_session, Post, Entry
from ui.components import FlagDots

class CardView(ft.Column):
    def __init__(self, page, state):
        super().__init__()
        self.page = page
        self.db = get_session()
        self.state = state
        self.posts = self.db.query(Post).join(Entry).filter(Entry.state == state).all()
        self.p_idx = 0 # Post Index
        self.e_idx = 0 # Entry Index within Post
        
        self.viewer = ft.Column()
        self.controls = [
            ft.IconButton(ft.icons.ARROW_BACK, on_click=lambda _: self.page.go("/")),
            self.viewer
        ]
        self.render_context()

    def render_card(self):
        if not self.posts or self.p_idx >= len(self.posts):
            return ft.Container(content=ft.Text("Queue Exhausted", size=20), alignment=ft.alignment.center, padding=50)

        post = self.posts[self.p_idx]
        leads = [e for e in post.entries if e.state == self.state]
        
        if self.e_idx >= len(leads):
            self.p_idx += 1
            self.e_idx = 0
            return self.render_card()

        lead = leads[self.e_idx]
        
        return ft.Card(
            content=ft.Container(
                padding=20,
                content=ft.Column([
                    # Carousel (Scrollable Images)
                    ft.Row([ft.Image(src=p, height=350, fit=ft.ImageFit.CONTAIN, border_radius=10) for p in (post.image_paths or [])], scroll="always"),
                    
                    # Progress Indicator (Option B: Which entry are we on in this post?)
                    ft.Text(f"Post: {post.shortcode} | Entry {self.e_idx+1} of {len(leads)}", weight="bold"),
                    ft.Row([ft.Container(expand=True, height=4, bgcolor=ft.colors.GREEN if i <= self.e_idx else ft.colors.GREY_900) for i in range(len(leads))]),
                    
                    # Dynamic Fields with Flag Dots
                    *[ft.Row([
                        ft.TextField(label=fv.field_key.upper(), value=fv.value, expand=True, on_change=lambda e, fv=fv: self.on_field_edit(e, fv)),
                        FlagDots(fv.meta)
                    ]) for fv in lead.field_values],
                    
                    # Decision Logic
                    ft.Row([
                        ft.ElevatedButton("REJECT", bgcolor="red", color="white", on_click=lambda _: self.transition(lead, "REJECTED")),
                        ft.ElevatedButton("REVIEW", bgcolor="orange", color="white", on_click=lambda _: self.transition(lead, "REVIEW")),
                        ft.ElevatedButton("ACCEPT", bgcolor="green", color="white", on_click=lambda _: self.transition(lead, "CONTENDER")),
                    ], alignment="center", spacing=20)
                ], spacing=15)
            )
        )

    def render_context(self):
        self.viewer.controls = [self.render_card()]
        if self.page: self.update()

    def on_field_edit(self, e, fv):
        fv.value = e.data
        fv.meta["superior"] = "HUMAN" # Human is Sacred
        self.db.commit()

    def transition(self, lead, target_state):
        lead.state = target_state
        self.db.commit()
        self.e_idx += 1
        self.render_context()
