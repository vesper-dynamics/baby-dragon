//! A standalone status display. No shell, provider, terminal lease or model.
use bd_cli::{Action, Operation, Program};
use bd_terminal::{Event, Key, Terminal, Virtual};
use bd_theme::{Depth, Design, Role};
use bd_ui::{Canvas, Frame};

fn main() {
    exercise_editor();
    let program = Program {
        name: "status",
        version: "1",
        about: "Preview one service",
        operations: &[Operation {
            name: "preview",
            about: "Render in memory",
            effect: "read",
            options: &[],
        }],
    };
    assert!(matches!(
        program.parse(["status", "preview"]),
        Ok(Action::Run(_))
    ));

    let mut terminal = Virtual::new(40, 6);
    terminal.push(Event::Input(Key::Enter));
    assert_eq!(terminal.read(std::time::Duration::ZERO).unwrap(), Event::Input(Key::Enter));
    let design = Design::parse("extends = 'paper'")
        .unwrap()
        .resolve(Depth::Ansi16);
    let (width, height) = terminal.size();
    let mut view = Canvas::new(width, height, design);
    let body = view.frame(view.area(), Frame::new("Service"));
    view.label(body, "Available", Role::Success);
    terminal
        .present(&view.finish().styled_rows().unwrap())
        .unwrap();
    assert!(terminal.frame().iter().any(|row| row.contains("Available")));
}

fn exercise_editor() {
    use bd_editor::{buffer::Actor, document::Document};
    use bd_ui::surface::Surface;
    let mut doc = Document::new("shared").unwrap();
    let p = doc
        .snapshot()
        .propose(Actor::Assistant, vec![(0..6, "agreed".into())])
        .unwrap();
    doc.edit(Actor::Human, 6..6, "!").unwrap();
    doc.apply(p).unwrap();
    let s = doc.snapshot();
    let mut surface = Surface::default();
    let result = surface
        .draw((500, 140), bd_ui::Theme::Vesper.into(), |c| {
            c.label(c.area(), s.line(0).unwrap(), Role::Keyword);
        })
        .unwrap();
    assert!(result.rows[0].contains("agreed!"));
}
