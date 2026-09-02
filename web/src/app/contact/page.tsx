"use client";

import {
  Field,
  FormPanel,
  PageHeader,
  TextArea,
  TextInput,
} from "@/components/forms/FormKit";

export default function ContactPage() {
  return (
    <div className="page-shell">
      <PageHeader
        eyebrow="Contact"
        title="Get in touch"
        description="Questions about the engines, data, or collaboration."
      />

      <form
        className="mx-auto max-w-md"
        onSubmit={(e) => {
          e.preventDefault();
          alert("Thanks — this demo form does not send mail yet.");
        }}
      >
        <FormPanel className="space-y-5">
          <Field label="Name">
            <TextInput required placeholder="Alex Morgan" />
          </Field>
          <Field label="Email">
            <TextInput required type="email" placeholder="alex@example.com" />
          </Field>
          <Field label="Message">
            <TextArea required placeholder="How can we help?" />
          </Field>
          <button type="submit" className="btn-primary w-full shadow-[4px_4px_0_#0a0a0a]">
            Send message
          </button>
        </FormPanel>
      </form>
    </div>
  );
}
