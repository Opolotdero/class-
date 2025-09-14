class Profile:
    def __init__(self, name, favorite_language, hobby, tech_stack, github_username, fun_fact):
        self.name = name
        self.favorite_language = favorite_language
        self.hobby = hobby
        self.tech_stack = tech_stack
        self.github_username = github_username
        self.fun_fact = fun_fact

    def introduce(self):
        print(f"Hi, I’m {self.name}. I love {self.favorite_language} and my hobby is {self.hobby}.")

    def show_stack(self):
        print("🧰 My Tech Stack:")
        for tool in self.tech_stack:
            print(f" - {tool}")

    def github_link(self):
        return f"https://github.com/{self.github_username}"

if __name__ == "__main__":
    my_profile = Profile(
        name="Opolot",
        favorite_language="Python",
        hobby="building cool automations",
        tech_stack=["Python", "Django", "Git", "VS Code", "PostgreSQL"],
        github_username="savage-dev",
        fun_fact="I once debugged a script in my sleep!"
    )

    my_profile.introduce()
    my_profile.show_stack()
    print("🔗 GitHub Profile:", my_profile.github_link())


