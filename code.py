from manim import *
class code(Scene):
    def construct(self):
        code_snippet = '''
        for i in range(0, 4):
        for j in range(i+1, 4):
        print(i, j)
        '''
        code = Code(
            code=code_snippet,
            tab_width=4,
            background="window",
            language="Python",
            font="Menlo",
            line_spacing = 0.75,
            style = Code.styles_list[9]
        ).scale(1.25) 
        self.play(Write(code))
        self.wait(3)
