# Remote card and manual drive

The integration includes a dashboard card for driving the vacuum by hand and for
switching cleaning mode and suction. It is loaded automatically when the integration
is set up, so there is no dashboard resource to add.

## Adding the card

Add a manual card to a dashboard:

```yaml
type: custom:robovac-remote-card
entity: vacuum.robovac
```

It also appears in the card picker as **RoboVac remote**.

### Options

| Option | Default | Description |
|---|---|---|
| `entity` | (required) | The vacuum entity. |
| `drive` | `true` | Show the drive arrows. Set `false` for models without manual drive; Start, Pause, Locate and Dock are still shown. |
| `repeat_ms` | `400` | How often a held arrow re-sends its direction, in milliseconds. |
| `modes` | `[auto, edge, small_room, spot]` | Cleaning mode buttons, in order. Leave out modes your model does not support. |
| `fan_speeds` | the entity's `fan_speed_list` | Suction buttons. "No suction" is left out by default. |

## Using it

- **Touch or mouse:** press and hold an arrow to keep driving. On many models each
  direction command only moves the robot for about a second, so the card re-sends it
  while the arrow is held.
- **Keyboard** (only while the card is on screen, and not while typing in a text
  field). Each button shows its key on tablets and computers:

  | Key | Action |
  |---|---|
  | Arrow keys | Drive (hold) |
  | Enter / Space | Start / Pause |
  | L / D | Locate / Dock |
  | A / E / R / S | Auto / Edge / Small room / Spot |
  | 1–9 | Suction, in the order shown |

  On the page showing the card, A, E and D are used by the card instead of Home
  Assistant's own shortcuts for those keys.
- **Game controller** (e.g. a PS4/PS5 controller paired over Bluetooth): left stick or
  D-pad drives; Cross start, Circle pause, Square locate, Triangle dock. Browsers only
  give web pages access to controllers over HTTPS, so this needs Home Assistant to be
  reached over HTTPS.
- While cleaning, the current mode and suction are highlighted. Some models only report
  them while cleaning.

## The `direction` command

The arrows use the `direction` command, which can also be sent from automations and
scripts on models that support manual drive:

```yaml
action: vacuum.send_command
target:
  entity_id: vacuum.robovac
data:
  command: direction
  params:
    direction: forward   # back, left or right
```
