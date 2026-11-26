# GitHub profile setup & maintenance

## 1. Apply the revision

The supplied original checkout already has `origin` set to `https://github.com/Marwij505/Marwij505.git` and branch `main`.

1. Extract the archive into a temporary folder.
2. Copy all files and folders inside it into the existing local `Marwij505` profile repository. Merge folders and replace matching files. Preserve the original `.git` directory. Do not copy these files into the portfolio repository.
3. Open `README.md` in VS Code and use Ctrl+Shift+V to preview the Markdown. Theme switching and SVG motion may differ from GitHub itself.
4. In the repository terminal, run:

```powershell
git status
git remote -v
git branch --show-current
git add README.md SETUP.md .gitignore scripts/build_assets.py assets/
git diff --cached --stat
git commit -m "Redesign GitHub profile and align with portfolio"
git push origin main
```

Inspect the staged changes before committing. If you have unrelated edits, stage only the intended paths. Open https://github.com/Marwij505 and verify links, icons, covers, the banner, light/dark themes, and mobile layout.

The profile README uses GitHub's special public repository named `Marwij505`. No hosting, database, JavaScript, API keys, or package installation is needed.

## 2. Suggested sidebar profile

The README cannot update sidebar settings. In GitHub **Edit profile**, use:

- Name: Marcell Juniar Wijaya
- Bio: `Informatics Student | Full-Stack Generalist & Data Enthusiast | Software Engineering, Web & Mobile Apps, Data & Databases`
- Location: Bekasi, Indonesia
- Website: https://marwij505.github.io/
- LinkedIn: https://www.linkedin.com/in/marcell-wijaya/

Suggested pinned repositories: `campus_app`, `task_management_laravel`, `help_desk`, `bakery_store`, and `marcell-wijaya_kelompok-5_kh002`. Pin manually from the profile. The suggested order emphasizes the current mobile project without implying it is complete.

## 3. Maintain the artwork

The four banner versions support light/dark color-scheme preferences and reduced motion, where supported by the viewer. Each banner has its own high-contrast palette. GitHub may use different theme preferences from the operating system. Check the live profile. If you prefer no motion, change the animated references to their `-static.svg` counterparts.

The 14 original technology SVG logos are in `assets/icons/`. The displayed copies in `assets/icons/display/` use neutral backing tiles for legibility on both themes. Three project screenshots were resized from the supplied portfolio; the two mobile covers are intentionally not screenshots. No third-party image API is required at display time.

Edit `scripts/build_assets.py` and run `python scripts/build_assets.py` to regenerate banners, tiles and covers. The script uses only the Python standard library. Commit the generated SVGs with the script. Increase `?v=3` in README banner references when changing them to help avoid stale caches.

## 4. Keep profile and portfolio in sync

Content is based on the supplied current portfolio HTML, including its project descriptions, GitHub links, academic information, and status labels. The profile keeps all 14 technologies together and distinguishes ongoing coursework and the SIS project from completed work. The planned AI integration is not represented as a delivered feature. Update semester, GPA and project status when they change; verify the portfolio CV link is accessible on the published website.

Technology logos remain the property of their respective owners. Original icon files are copied from the supplied portfolio; the source is not independently re-licensed by this project.

## 5. Publish safely

Before promoting public repositories, confirm there are no API secrets, private student records, or sensitive test data in the linked projects or screenshots. This revision does not audit the source code of the linked projects, change repository visibility, or push anything to GitHub.
