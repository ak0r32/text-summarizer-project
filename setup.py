import setuptools
with open("README.md", "r", encoding="utf-8") as f:
    long_description = f.read()



    _version_ = "0.0.0"
    REPO_NAME = "text-summarizer-project"
    AUTHOR_USER_NAME = "Ak0r32"
    SRC_REPO = "textSummarizer"
    AUTHOR__EMAIL = "kumaraniket59141@gmail.com"



setuptools.setup(
    name=SRC_REPO,
    version=_version_,
    author=AUTHOR_USER_NAME, 
    author_email=AUTHOR__EMAIL,
    description="A simple text summarizer project",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url=f"https://github.com/{AUTHOR_USER_NAME}/{REPO_NAME}",
    packages=setuptools.find_packages(),
    classifiers=[
        "Programming Language :: Python :: 3",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
    ],
    python_requires=">=3.6",
)