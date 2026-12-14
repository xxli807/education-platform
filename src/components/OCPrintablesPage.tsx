import { ocPrintables } from '../data/printables';
import PrintablesPage from './PrintablesPage';

/** "OC Printables" card: OC-style Reading / Maths Reasoning / Thinking Skills A4 papers. */
function OCPrintablesPage() {
  return <PrintablesPage collection={ocPrintables} />;
}

export default OCPrintablesPage;
