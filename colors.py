class Color():
    def __init__(self, red, green, blue, fact):
        self.red = red
        self.green = green
        self.blue = blue
        self.fact = fact

# Allowed Colors: red, green, blue, cyan, magenta, yellow
colors = {
    'read': Color(255, 0, 0, 'Red is the first color babies can see clearly as their vision develops.'),
    'green': Color(0, 255, 0, 'Why did the color green get promoted? Because it was always growing on people!'),
    'blue': Color(0, 0, 255, 'Blue drifts across the sky. A quiet wave, a softened sigh.'),
    'cyan': Color(0, 255, 255, 'Cyan is often associated with clear tropical water, electric signs, fresh mint, and a cool, futuristic glow'),
    'magenta': Color(255, 0, 255, 'Magenta often feels bold, creative, energetic, and a little unconventional. It blends the passion of red with the calm of blue, so it can suggest confidence, imagination, and playful self-expression.'),
    'yellow': Color(255, 255, 0, "Yellow is the most visible color to the human eye, which is why it’s often used for warning signs, taxis, and school buses.")
}