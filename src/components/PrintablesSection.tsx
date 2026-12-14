import { year3Printables } from '../data/printables';
import PrintablesPage from './PrintablesPage';

/** "Printable Tests" card: Year 3 Maths + English A4 papers. */
function PrintablesSection() {
  return <PrintablesPage collection={year3Printables} />;
}

export default PrintablesSection;
