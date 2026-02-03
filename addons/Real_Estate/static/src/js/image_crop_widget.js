/** @odoo-module **/

import { registry } from "@web/core/registry";
import { ImageField } from "@web/views/fields/image/image_field";

export class ImageCropField extends ImageField {

    async _onFileUploaded(ev) {
        const file = ev.target.files[0];
        if (!file) {
            return;
        }

        const reader = new FileReader();
        reader.onload = () => {
            this._openCropper(reader.result);
        };
        reader.readAsDataURL(file);
    }

    _openCropper(imageSrc) {
        const img = document.createElement("img");
        img.src = imageSrc;
        img.style.maxWidth = "100%";

        const modal = document.createElement("div");
        modal.style.position = "fixed";
        modal.style.top = "0";
        modal.style.left = "0";
        modal.style.width = "100%";
        modal.style.height = "100%";
        modal.style.background = "rgba(0,0,0,0.6)";
        modal.style.zIndex = "9999";
        modal.style.display = "flex";
        modal.style.alignItems = "center";
        modal.style.justifyContent = "center";

        const box = document.createElement("div");
        box.style.background = "#fff";
        box.style.padding = "10px";

        box.appendChild(img);
        modal.appendChild(box);
        document.body.appendChild(modal);

        const cropper = new Cropper(img, {
            aspectRatio: 1,
            viewMode: 1,
        });

        const saveBtn = document.createElement("button");
        saveBtn.innerText = "Save";
        saveBtn.style.marginTop = "10px";

        saveBtn.onclick = () => {
            const canvas = cropper.getCroppedCanvas();
            const base64 = canvas.toDataURL("image/png");

            // ✅ الطريقة الصحيحة لتحديث field
            this.props.update(base64.split(",")[1]);

            cropper.destroy();
            modal.remove();
        };

        box.appendChild(saveBtn);
    }
}

registry.category("fields").add("image_crop", ImageCropField);
