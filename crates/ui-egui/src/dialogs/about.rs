use super::Dialog;

/// Help ▸ About MozaffCells: the app and its contributors (a single static line).
pub(super) fn about(ui: &mut egui::Ui, d: &mut Dialog) {
    let _ = d;
    ui.heading(crate::channel::name());
    ui.label(format!("Version {}", crate::channel::version()));
    if let Some(commit) = crate::channel::commit() {
        ui.label(egui::RichText::new(format!("Built from {commit}")).small());
    }
    ui.add_space(4.0);
    ui.label("A clean-room, open-source, Rust-native spreadsheet.");
    ui.label("Contributors: MozaffCells contributors.");
    ui.hyperlink_to("smozaff.github.io/apps/mozaffcells", "https://smozaff.github.io/");
}
