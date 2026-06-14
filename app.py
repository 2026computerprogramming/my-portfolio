import flet as ft

# We keep the function async so we can use 'await' for the url launcher
async def main(page: ft.Page):
    page.title = "Mathias Fulayi - Web Portfolio"
    page.bgcolor = "#111418"
    page.padding = 20
    
    ACCENT_COLOR = "#00E5FF"
    
    content_container = ft.Container(expand=True)

    # Clean navigation using standard page.update()
    async def navigate(e):
        try:
            index = int(e.control.selected_index)
        except (ValueError, TypeError):
            return
            
        if index == 0:
            content_container.content = get_profile()
        elif index == 1:
            content_container.content = get_timeline()
        elif index == 2:
            content_container.content = get_matlab()
        elif index == 3:
            content_container.content = get_blog()
        elif index == 4:
            content_container.content = get_github()
        
        page.update()  # Fixed: Standard update handles async contexts automatically now

    # Corrected Launcher Engine using modern Flet syntax
    async def play_video(e):
        # This securely calls the browser to launch your mp4 file
        await page.launch_url_async("assets/reflection_video.mp4")

    # --- Structural Layout Sections ---
    def get_profile():
        return ft.Column([
            ft.Text("FULAYI MK", size=32, weight=ft.FontWeight.BOLD, color=ACCENT_COLOR),
            ft.Text("ROLE: FUNCTIONAL TESTING", size=18, color="#9E9E9E"),
            ft.Text("STUDENT NUMBER: 225044870", size=14, color="#757575", font_family="monospace"),
            ft.Divider(color="#212529"),
            ft.Text("Quality assurance lead for the EngiTriad software suite. Responsible for system validation across ConcreteSlab, CorroMet, and BlastGuard modules.", size=16),
            ft.Text("\nSkills:", size=18, weight=ft.FontWeight.BOLD),
            ft.Row([ft.Chip(label=ft.Text(s)) for s in ["Python", "JavaScript", "Flet", "Git"]])
        ], scroll=ft.ScrollMode.ALWAYS, expand=True)

    def get_timeline():
        return ft.Column([
            ft.Text("Project Timeline", size=24, weight=ft.FontWeight.BOLD),
            ft.Text("• Week 1-2: Environment validation and configuration matrix setups.", size=14),
            ft.Text("• Week 3-4: Boundary constraint tests on structural densities (1440 kg/m³).", size=14),
            ft.Text("• Week 5-6: Core Arrhenius kinetics validation for metallic lifespans.", size=14),
            ft.Text("• Week 7-8: Integration test loops on safety vibration (PPV) models.", size=14),
        ], scroll=ft.ScrollMode.ALWAYS, expand=True)

    def get_matlab():
        courses = [
            ("Explore Data with MATLAB Plots", "100% Complete", "2 May 2026"),
            ("MATLAB Onramp", "100% Complete", "2 May 2026"),
            ("Make and Manipulate Matrices", "100% Complete", "2 May 2026"),
            ("Calculations with Vectors and Matrices", "100% Complete", "2 May 2026"),
            ("Computer Vision Onramp", "100% Complete", "100% Complete"),
            ("Introduction to Finite Element Analysis with MATLAB", "100% Complete", "10 May 2026"),
        ]
        grid_items = []
        for name, status, date in courses:
            grid_items.append(ft.Container(
                content=ft.Column([
                    ft.Icon(ft.Icons.CARD_MEMBERSHIP, color=ACCENT_COLOR, size=32),
                    ft.Text(name, size=13, weight=ft.FontWeight.BOLD, text_align=ft.TextAlign.CENTER),
                    ft.Text(status, size=11, color=ACCENT_COLOR),
                    ft.Text(f"Date: {date}", size=10, color="#757575"),
                    ft.Text("Issued to: Mathias Fulayi", size=10, color="#9E9E9E", italic=True)
                ], alignment=ft.MainAxisAlignment.CENTER, horizontal_alignment=ft.CrossAxisAlignment.CENTER),
                bgcolor="#1A1D24", padding=15, border_radius=8
            ))
        return ft.Column([
            ft.Text("MATLAB Achievement Hub", size=24, weight=ft.FontWeight.BOLD),
            ft.Text("Verified course completions from the MathWorks Learning Center.", size=14, color="#9E9E9E"),
            ft.Divider(color="#212529", height=15),
            ft.GridView(controls=grid_items, expand=True, max_extent=240, child_aspect_ratio=0.85, spacing=15)
        ], expand=True)

    def get_blog():
        return ft.Column([
            ft.Text("Technical Blog & Semester Reflection", size=24, weight=ft.FontWeight.BOLD),
            ft.Text("Contains verified conceptual validations and my individual submission deliverables.", size=14, color="#9E9E9E"),
            ft.Divider(color="#212529", height=15),
            
            # --- SOLID, UNCRASHABLE MEDIA DASHBOARD CARD ---
            ft.Card(
                content=ft.Container(
                    content=ft.Column([
                        ft.Text("Semester Project Reflection Video", size=18, weight=ft.FontWeight.BOLD, color=ACCENT_COLOR),
                        ft.Text("Individual contribution summary log (Strict 1m:30s compliance limit).", size=12, color="#9E9E9E"),
                        ft.Container(
                            content=ft.Column([
                                ft.Icon(ft.Icons.PLAY_CIRCLE_FILLED_ROUNDED, size=56, color=ACCENT_COLOR),
                                ft.Text("OPEN PROJECT VIDEO STREAM", size=15, weight=ft.FontWeight.BOLD, color="#FFFFFF"),
                                ft.Text("Click to view individual presentation file seamlessly", size=12, color="#757575")
                            ], alignment=ft.MainAxisAlignment.CENTER, horizontal_alignment=ft.CrossAxisAlignment.CENTER),
                            bgcolor="#0D0F12",
                            height=180,
                            border_radius=8,
                            on_click=play_video  
                        )
                    ]), padding=15
                )
            ),
            
            # --- Technical Concept Cards ---
            ft.Card(content=ft.Container(content=ft.Column([
                ft.Text("1. Validating Arrhenius Equations in CorroMet", size=18, weight=ft.FontWeight.BOLD, color=ACCENT_COLOR),
                ft.Markdown(
                    "$$\nk = A \\cdot e^{-\\frac{E_a}{R \\cdot T}}\n$$",
                    selectable=True,
                    extension_set=ft.MarkdownExtensionSet.GITHUB_WEB,
                ),
                ft.Text("Tested temperature boundary exceptions to avoid division-by-zero crashes.", size=13)
            ]), padding=15)),
            
            ft.Card(content=ft.Container(content=ft.Column([
                ft.Text("2. Volumetric Mass Calculations", size=18, weight=ft.FontWeight.BOLD, color=ACCENT_COLOR),
                ft.Markdown(
                    "$$\n\\text{Total Mass } (M) = \\sum_{i=1}^{n} (V_i \\times \\rho_i)\n$$",
                    selectable=True,
                    extension_set=ft.MarkdownExtensionSet.GITHUB_WEB,
                ),
                ft.Text("Verified structural mass matrix mapping transformations using standard material variables.", size=13)
            ]), padding=15))
        ], scroll=ft.ScrollMode.ALWAYS, expand=True)

    def get_github():
        return ft.Column([
            ft.Text("GitHub Evidence & Integration Log", size=24, weight=ft.FontWeight.BOLD),
            ft.Text("Repository: UNAM-I3691CP-Triad_Of_Terror-ENGITRIAD", size=13, color="#9E9E9E", font_family="monospace"),
            ft.Divider(color="#212529", height=15),
            
            ft.Text("Verified Pull Request History", size=16, weight=ft.FontWeight.BOLD),
            ft.Card(
                content=ft.ListTile(
                    leading=ft.Icon(ft.Icons.MERGE_TYPE, color="#B388FF"),
                    title=ft.Text("Pull Request #13: Integrated functional testing assertions for app core module"),
                    subtitle=ft.Text("Merged successfully into main branch. Validated functional logic pipeline.")
                )
            ),
            ft.Card(
                content=ft.ListTile(
                    leading=ft.Icon(ft.Icons.COMMIT, color="#81C784"),
                    title=ft.Text("Commit Reference: Revamp Blast planner boundary validations"),
                    subtitle=ft.Text("Ensured Peak Particle Velocity calculation safety limits do not bypass error limits.")
                )
            ),
            
            ft.Text("\nIndividual Contribution Summary:", size=16, weight=ft.FontWeight.BOLD),
            ft.Container(
                content=ft.Text(
                    "Operating within a large-scale development cluster introduces integration hazards. "
                    "By managing targeted functional validation scripts on the main code framework, I cross-verified that "
                    "the calculations in the ConcreteSlab mix equations and the newly integrated Blast Guard planner "
                    "yielded exact engineering outcomes before production merges.",
                    size=14
                ), 
                bgcolor="#1A1D24", padding=15, border_radius=5
            )
        ], scroll=ft.ScrollMode.ALWAYS, expand=True)

    # --- Control Surface Initialization ---
    sidebar = ft.NavigationRail(
        selected_index=0,
        label_type=ft.NavigationRailLabelType.ALL,
        destinations=[
            ft.NavigationRailDestination(icon=ft.Icons.PERSON, label="Profile"),
            ft.NavigationRailDestination(icon=ft.Icons.TIMELINE, label="Timeline"),
            ft.NavigationRailDestination(icon=ft.Icons.SCHOOL, label="MATLAB Hub"),
            ft.NavigationRailDestination(icon=ft.Icons.BOOK, label="Blog"),
            ft.NavigationRailDestination(icon=ft.Icons.CODE, label="GitHub"),
        ],
        on_change=navigate,
        bgcolor="#14171A"
    )

    content_container.content = get_profile()
    
    # Fixed: Standard page.add() clean layout execution
    page.add(
        ft.Row(
            [
                sidebar, 
                ft.VerticalDivider(width=1, color="#212529"), 
                content_container
            ], 
            expand=True
        )
    )

ft.app(target=main)