import React from "react";
import Button from "@mui/material/Button";
import Dialog from "@mui/material/Dialog";
import DialogActions from "@mui/material/DialogActions";
import DialogContent from "@mui/material/DialogContent";
import DialogTitle from "@mui/material/DialogTitle";
import TextField from "@mui/material/TextField";
import Divider from "@mui/material/Divider";

const UpdateDialog = ({ state }) => {
  return (
    <Dialog
      open={state.isUpdateDialog}
      onClose={state.toggleUpdateDialog}
      fullWidth
      maxWidth='md'
    >
      <DialogTitle>{"サンプルを編集"}</DialogTitle>
      <DialogContent>
        <TextField
          {...state.form.content}
          fullWidth
          multiline
          minRows={3}
          sx={{ mt: 1 }}
        />
      </DialogContent>
      <Divider />
      <DialogActions>
        <Button
          size={"large"}
          variant={"outlined"}
          onClick={state.toggleUpdateDialog}
        >
          {"キャンセル"}
        </Button>
        <Button size={"large"} variant={"contained"} onClick={state.update} disabled={state.isPending}>
          {"更新"}
        </Button>
      </DialogActions>
    </Dialog>
  );
};

export default UpdateDialog;
