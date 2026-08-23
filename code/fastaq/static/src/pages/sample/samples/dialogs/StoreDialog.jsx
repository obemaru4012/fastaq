import React from "react";
import Button from "@mui/material/Button";
import Dialog from "@mui/material/Dialog";
import DialogActions from "@mui/material/DialogActions";
import DialogContent from "@mui/material/DialogContent";
import DialogTitle from "@mui/material/DialogTitle";
import TextField from "@mui/material/TextField";
import Divider from "@mui/material/Divider";

const StoreDialog = ({ state }) => {
  return (
    <Dialog
      open={state.isStoreDialog}
      onClose={state.toggleStoreDialog}
      fullWidth
      maxWidth='md'
    >
      <DialogTitle>{"サンプルを追加"}</DialogTitle>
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
          onClick={state.toggleStoreDialog}
        >
          {"キャンセル"}
        </Button>
        <Button size={"large"} variant={"contained"} onClick={state.store} disabled={state.isPending}>
          {"登録"}
        </Button>
      </DialogActions>
    </Dialog>
  );
};

export default StoreDialog;
