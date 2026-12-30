# T3 Code Studio Theme

A dark, music-studio theme for T3 Code. Tape Room's warm brown panels and brass accents, Subtle Moss text and focus colours, a speaker-grille background, and controls borrowed from a recording desk.

![A new thread with no project selected: thread cards with transport strips, the Snoozed and Settled shelves, the bar ruler under the header, and the synth-style composer with piano keys](images/overview.png)

## Preview

Screenshots from the current Studio theme in T3 Code Nightly on Windows, using the Tape Room + Subtle Moss palette and off-white piano keys. The arrangement ruler and record grooves images are renders of the same stylesheet on a simplified copy of the app.

**Sidebar.** Native project icon colors, warm brown thread cards, and the play / pause / stop strips. The selected thread has an orange left edge; the unread **Done** thread below it has a green edge. The **Working** and **Settled** shelves appear below the other threads.

![Sidebar](images/sidebar-shelves.png)

**Wide composer.** Three complete piano octaves end on a full B key beside the model and reasoning controls. The attachment and selector panels cover the keyboard behind them. This capture shows the red stop control while an agent is running; submit and steer controls use a green play triangle. Composers wider than 600px and up to 900px show two complete octaves in the same arrangement.

![Wide composer with three complete octaves and a red stop control](images/composer-wide.png)

**Condensed composer.** At 600px or less, two full-width octaves sit behind the attachment, model/reasoning, and green play controls, without the surrounding brown control panels.

![Condensed composer with controls over two octaves of piano keys](images/composer-condensed.png)

**Playing keys.** While the composer is focused and has text, the keys loop an eighth-note trance riff: a brass melody in the upper octave over a pumping off-beat bass in the lower one. One loop takes 6.96 seconds at 138 BPM.

![Composer keys lighting through one loop of the riff](images/composer-keys.gif)

**Arrangement ruler.** The thread header ends in a numbered bar ruler above the brass line. The white playhead follows how far the conversation is scrolled.

![Thread header with a numbered bar ruler starting at the left edge and a playhead partway along](images/arrangement-ruler.png)

**Record grooves.** T3 Code's chat history ticks sit on a strip of vinyl beside the conversation, one groove per message you sent. Brass grooves are the turns on screen. Hover a groove to drop the needle and preview that turn, or click to jump to it.

<img src="images/record-grooves.png" alt="Chat history ticks drawn as record grooves, with a needle on the hovered groove and a preview card labelled Turn 5 of 12" width="400">

**Scrollbar fader.** Vertical scrollbars are a fader slot with level ticks beside it, and the cap moves with the scroll position. This conversation is scrolled 40% of the way down.

<img src="images/scroll-fader.png" alt="Scrollbar drawn as a fader slot with tick marks and a two-tone fader cap 40% of the way down" width="71">

**Issue comments.** The dark sage comment box blurs the text scrolling behind it and leaves the fader and its tick marks visible. This browser preview recreates the issue panel.

![The Leave a comment box ends just before the scrollbar ticks](images/issue-comment.png)

**Usage limits.** Each limit bar is an LED ladder that runs green, amber, then red from left to right. Lit segments show what is left, dark segments what is used, and the ivory fader cap is T3's pace marker.

![Usage limits view with LED ladder meters and brass pace markers](images/usage-led-meters.png)

**Project dropdowns.** The new-thread project picker and the sidebar project filter look like an iPod playlist: an LCD title bar, numbered tracks, a brass bar with ▶ on the highlighted row, and ♪ in place of the current project's number.

<img src="images/project-playlist.png" alt="Project picker styled as a playlist with track numbers and a brass highlighted row" width="360">

**Session controls.** Tool calls, approvals, compaction, worktree setup, menus, and the terminal header. This is a render of the same stylesheet on a simplified copy of the app.

![Tool calls as green clips with a brass running clip, an approval card with red and green drum pad buttons, compaction notes on torn white tape, setup status LEDs, brass menu highlights, and a terminal rack header](images/session-controls.png)

## What it changes

- **Sidebar:** warm brown rounded thread cards with a play / pause / stop strip. Play lights green while a thread is working, pause brass when idle, stop grey when settled. When a thread needs you, the third button takes over: a blinking red record-arm light for a tool call waiting on approval, a red talkback mic when the agent asked a question, and a solid red stop key when the run failed. Native project icons keep their colors. On hover or keyboard focus, the transport strip is fully replaced by the native snooze and settle actions, which appear as console-style fast-forward (snooze) and stop (settle) buttons, keeping their original tooltips and behavior. Done or unread threads get a green left edge; the selected thread gets an orange edge instead. Threads with an unsent draft get a yellow tint. Pinned threads have a brass frame and pin, and snoozed threads have a blue `M` for mute.
- **Brand:** the app title reads "T3 Code Studio" with a small speaker icon, and the back / forward arrows are plain chevrons.
- **Conversation:** one subtle, uniform grille layer on the chat canvas, sage `INPUT` / `OUTPUT` labels with a small LED, and code blocks styled as rack units. The composer has no blurred glass backdrop or outer shadow to darken the grille underneath it.
- **Tool calls:** each call or group of calls is an arrangement clip: green when finished, red when it failed. An open group is one region with its steps listed inside, and long groups scroll without a visible scrollbar. The running one turns brass with a blinking launch arrow, which stays lit with reduced motion.
- **Approvals:** a red-outlined card with a record light and drum pad buttons, red for decline and green for approve.
- **Compaction:** the note marking where older context was summarized is handwritten on a torn strip of white console tape, in red ink if it failed. The handwriting uses Ink Free on Windows and falls back to another handwritten font elsewhere.
- **Worktree setup:** each step has a power-up LED: dark while pending, amber while running or on a warning, green when done, red if it failed.
- **Composer:** a brushed synth-style top panel with T3 branding, vents, screws, and unlabelled USB/DC sockets; two or three complete octaves of off-white piano keys starting on C, with solid brown attachment and selector panels when the composer is wider than 600px (full-width keys with overlapping controls in smaller composers), a brass knob for the model and reasoning picker, a header LED that turns green with a brass border while focus is inside the composer, a green play triangle for sending, keys that loop an eighth-note trance riff in brass while the focused prompt has text (two A keys an octave apart, held still, with reduced motion), and a red button with a black circle and a pulsing red glow to stop the running agent (glow animation respects reduced motion).
- **Arrangement ruler:** the thread header ends in a numbered bar ruler with beat ticks above the brass line. A playhead follows how far the conversation is scrolled.
- **Chat history:** the ticks beside the conversation are record grooves centred between the sidebar and the messages, brass for the turns on screen. The hovered groove gets a needle and a frosted sage card with its position, such as `Turn 5 of 12`. In very long threads T3 Code groups several turns into one tick, so the numbers count ticks. The previous / next turn arrows are hidden; to step between turns from the keyboard, assign keys to T3 Code's `thread.previousTurn` and `thread.nextTurn` commands.
- **Scroll to end:** a skip-to-end transport key. While the agent is working it also shows the current status, such as `Working...`.
- **Worked for:** the collapsed row for finished work is a small play pill with the length as a track time, so `Worked for 4m 12s` reads `4:12`. A stopped run shows a red stop square instead of the green play triangle. The triangle points down while the row is open. A small embedded font draws the icon and the time, so the text underneath stays the same. In other languages the pill always shows the play triangle.
- **Reasoning levels:** a large plugin-style knob below the list, with a tick for each level and a brass arc that fills up to the selected one. On narrow screens the knob sits beside the list.
- **Machine strip:** the machine, workspace, branch, and permissions icons under the composer each sit on a small keycap. Hovering a control, or opening its menu, lights only the keycap in sage glass.
- **Model menu:** providers sit in round patch jacks with a brass glow around the active one, a green light marks the model in use, and the `Alt` shortcuts are small keys at the right edge of each row, like shortcuts everywhere else in the app. The permissions icon has the same keycap as the machine strip, and Ultracode is a push key that lights up in sage glass while it is on.
- **Permissions:** the four levels are push keys, and the active one lights up in sage glass. When a thread uses a different level from your default, it shows as an extra section on the end of the model box.
- **Files and mentions:** each chip is a small audio clip in the colour T3 Code gives its type. Images, which have no colour of their own, are orange.
- **Side panel tabs:** a row of raised keys. The open tab is dark green smoked glass with sage text. The Summary, Timeline, and Code tabs on pull requests match, and so do the panel buttons beside the tabs and in the title bar.
- **Buttons:** normal buttons, dropdown fields, and on/off buttons are raised brown keys, main actions are brass, and delete buttons are dark red. Anything switched on or selected is dark green smoked glass. Choices where you pick one, like Write / Preview or stacked / split diffs, are a joined strip of keys, and so are the sidebar icons. Minor buttons stay unframed.
- **Fields and choices:** text fields are dark recessed slots with a sage edge while you type. Checkboxes and radio buttons are small keys that light up as green lamps. The chosen option in the permissions menu is dark green smoked glass.
- **Agent questions:** answers are a bank of push buttons. The chosen one stays pressed in with its lamp lit.
- **Stashed prompts:** a sample browser with a brass highlighted row. The waveforms are decorative.
- **Notifications:** rack power units with cooling vents and a jewel lamp: red for errors, yellow for warnings, green for success, blue for info, and blinking brass while something loads. The dismiss button sits inside the unit, and the vents make way when the notification has a button of its own.
- **Confirmations:** raised keys under a thin brass line, which turns red when the action deletes something.
- **Empty pages:** three brass LEDs light in turn in place of the page icon. They stay lit with reduced motion.
- **Project dropdowns:** the new-thread project picker and the sidebar project filter look like an iPod playlist: a backlit LCD title bar, numbered tracks, a brass bar with ▶ on the highlighted row, ♪ in place of the current project's number, and a plain thin scrollbar instead of the fader.
- **Menus:** the highlighted row in menus, dropdowns, the model picker, and the command palette is brass, and the command palette has an LCD title bar. Right-click menus in the desktop app are drawn by the operating system and keep their look.
- **Usage limits:** each limit bar is an LED ladder. Lit segments show what is left and run green to amber (60%) to red (80%) from left to right, like a DAW meter; used segments stay dark. The pace marker is an ivory fader cap, like the ones on the scrollbars; at 0% it drops to the far left. Each limit sits on a rack unit with screws in its ears.
- **Cost and token usage:** the chart is an LED spectrum analyzer: each provider's usage is a stack of small LED blocks that are either fully lit or off, so heights step to the nearest block. The biggest provider is solid and sits at the back; smaller ones in front are see-through. Codex is grey instead of T3's near-white, so overlaps stay easy to read. Unlit blocks stay faintly visible behind them. Hover for exact values. A model's detail window uses the same analyzer.
- **Usage tables:** the breakdown by model or day under Usage > Cost and Tokens has a dark header with brass labels and striped rows, like the tables in chat.
- **Thread details:** the project script is a warm drum pad. Merge is a green drum pad, or red when the action is a fix. Every group label ends in an engraved line. Session and weekly limits, context, CPU, memory, and disk are rows of the same LED ladder, all one length. Memory and disk stack their readouts on two small lines to leave room for the bars. Small labels name the provider and the machine group; click the provider label to fold its limits. Claude, Codex, OpenCode, and Pi keep the label when they report no limits. Limits follow T3's left or used setting, with a slim ivory fader cap for the pace marker, and turn amber or red when T3 flags them. The other rows light what is in use. The whole context bar turns amber at 80% and red at 90%, and an ivory tick marks where T3 compacts the context automatically, when that is set. The whole machine bars turn amber or red when T3 reports that work is waiting on that resource.
- **Updates:** the update button is a round key whose edge lights green when an update is available. While updating it widens into a status pill with a pulsing ring, or a filling one while the app downloads. Amber means slow and red means failed. Provider update notices use a matching status LED.
- **Scrollbars:** a slot with a fader cap. Vertical scrollbars have seven small fader ticks to the left of the cap.
- **Switches:** a recessed dark slot that turns sage when on, with a brass thumb when the setting is mixed.
- **Checkboxes:** small drum pads that light green when ticked and brass when only some items are ticked.
- **Markdown:** tables are rack readouts with a dark header, a brass line, and striped rows. Task lists use LEDs (green when done), inline code looks like recessed display text, and lists use brass play triangles for bullets and bar.beat numbers for steps (nested steps read 2.1, 2.2, and steps inside bullets read 01, 02). Headings are monospace, with the top two levels in sand over a brown strip that fades out and the third in plain grey-tan, quotes look like MIDI clips, and dividers are a sage waveform.
- **Terminal:** a rack header labelled `TERMINAL` with a level meter (decorative, it does not react to output), warm charcoal background, moss-tinted ivory text, brass cursor.
- **Status colours:** success and info use the theme's green and blue, and search matches are highlighted in brass.

## Install

1. Download `studio.json`.
2. In T3 Code, open **Settings > Appearance > Import theme** and pick the file.
3. Choose **Studio**.

The JSON includes the CSS. It also embeds one small font for the track times. There are no scripts or remote assets.

### Set it for a whole environment

With the `t3` CLI on your PATH, run from the repository root:

```
t3 theme set ./studio.json --id studio
```

This publishes the theme to the T3 themes folder and switches connected web and desktop clients to it.

## Editing the theme

Edit `studio.css`, then run (requires Node.js):

```
node scripts/apply-theme.mjs --watch
```

On each save it copies `studio.css` into the `css` field of `studio.json`, checks that the CSS stays under T3's 100,000-character limit, and runs `t3 theme set`, so the open app updates as you edit. Drop `--watch` to apply once, or use `--no-apply` to only sync and check. Other flags, such as `--base-dir <dir>`, go to the local `t3 theme set`.

### Apply on other machines

Add `--remote <host>` (repeatable) to also apply the theme on another machine over SSH, for example one reached through Tailscale:

```
node scripts/apply-theme.mjs --remote laptop
```

The script copies `studio.json` into `~/.t3/userdata/themes/` on that host and runs `t3 theme set studio` there. The host needs:

- Key-based SSH login with no password prompt, so `ssh <host> hostname` works on its own. An alias in `~/.ssh/config` keeps the name short.
- An SSH server. On Windows, enable the built-in **OpenSSH Server**.
- `t3` on its PATH in SSH sessions.
- An existing `~/.t3/userdata/themes/` folder (the default T3 data location). The script does not create it, so if the folder is missing or T3 keeps its data elsewhere, the copy fails with an `scp` error. Create the folder once on that host to fix it.

If one machine fails, the others are still updated and the script exits with an error.

## Files

| File | Purpose |
| --- | --- |
| `studio.json` | The importable theme: color palette plus the CSS. |
| `studio.css` | The same CSS as a separate file, for reading and editing. |
| `scripts/build-track-font.py` | Rebuilds the embedded track time font. Only needed to change how times are drawn. |
| `scripts/apply-theme.mjs` | Syncs `studio.css` into `studio.json`, checks it, and applies it with `t3 theme set`. |

If you edit `studio.css`, sync it into `studio.json` before importing (`node scripts/apply-theme.mjs --no-apply` does this). T3 allows up to 100,000 characters of CSS. Native CSS nesting shares the theme selector while preserving its specificity.

## Limits

- Built and checked on the T3 Code desktop app (Nightly, Windows). The native mobile app and other platforms are untested.
- The theme is CSS only. The transport strip, piano keys, and knob are visual; they do not add new actions.
- Many rules rely on T3's internal markup. A T3 update can stop individual rules from applying; the rest of the theme keeps working.
- Dark appearance only.
- Older T3 Code versions, including 0.1.8, refuse theme files over 32 KiB. Studio is larger than that, so update T3 Code if it reports that the file is too large. 0.1.17 accepts it.

## Troubleshooting

**The piano keys show two A keys an octave apart and never play the riff.** Your OS has reduced motion turned on, and the theme respects it by holding the keys still and stopping the stop button's glow. To get the animation back, turn motion on in your OS settings:

- Windows: Settings > Accessibility > Visual effects > **Animation effects** on. Virtual machines and remote desktop setups often ship with this off.
- macOS: System Settings > Accessibility > Display > **Reduce motion** off.
- Linux (GNOME): Settings > Accessibility > **Reduce animation** off.

Restart T3 if the change doesn't apply right away.

## License

MIT. See [LICENSE](LICENSE). The embedded track time font is a modified subset of [JetBrains Mono](https://github.com/JetBrains/JetBrainsMono), copyright 2020 The JetBrains Mono Project Authors, under the [SIL Open Font License 1.1](https://openfontlicense.org).
